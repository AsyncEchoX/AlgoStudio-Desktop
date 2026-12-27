. "$PSScriptRoot\digest.ps1"
# Download the exact MSYS2 UCRT64 packages listed in the checked-in lock file.
# Shell changes are local to the process. An app user never runs this build script.
function Initialize-AlgoToolchain {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$ProjectRoot,[switch]$Offline)
    $manifest = Join-Path $PSScriptRoot 'cpp-toolchain.tsv'
    $base = Join-Path $ProjectRoot 'build\toolchain'
    $cache = Join-Path $base 'packages'
    $toolchain = Join-Path $base 'cpp'
    $stamp = Join-Path $base 'cpp.sha256'
    $signature = (Get-AlgoFileDigest $manifest)
    $valid = (Test-Path -LiteralPath $stamp) -and ((Get-Content -Raw -LiteralPath $stamp).Trim() -eq $signature)
    $bins = @('bin\g++.exe','bin\gdb.exe','bin\python.exe','include\windows.h','lib\libkernel32.a','share\gdb\python')
    foreach($item in $bins) {
        if(!(Test-Path -LiteralPath (Join-Path $toolchain $item))){$valid=$false}
    }
    if(!$valid) {
        [void][IO.Directory]::CreateDirectory($cache)
        $expand = Join-Path $base ('extract-'+[Guid]::NewGuid().ToString('N').Substring(0,8))
        [void][IO.Directory]::CreateDirectory($expand)
        $files = @(Get-Content -LiteralPath $manifest -Encoding UTF8)
        $index = 0
        foreach($row in $files) {
            $index++
            $fields = $row.Split([char]9)
            $name=$fields[0]
            $hash=$fields[1]
            if($name -notmatch '^mingw-w64-ucrt-x86_64-[A-Za-z0-9+._-]+\.pkg\.tar\.zst$' -or $hash -notmatch '^[a-f0-9]{64}$') {throw 'Malformed GNU toolchain lock file.'}
            $file = Join-Path $cache $name
            Write-Host ("C++20 [{0}/{1}] {2}" -f $index,$files.Count,$name)
            if(!(Test-Path -LiteralPath $file) -or (Get-AlgoFileDigest $file) -ne $hash) {
                if ($Offline) { throw "Missing or invalid pinned archive. Place $name in $cache or build once online." }
                foreach($hostName in @('repo.msys2.org','mirror.msys2.org')) {
                    & curl.exe -sSfL --proto '=https' --proto-redir '=https' --connect-timeout 25 --retry 2 --max-time 480 -o "$file.part" "https://$hostName/mingw/ucrt64/$name"
                    if($LASTEXITCODE -eq 0 -and (Get-AlgoFileDigest "$file.part") -eq $hash) {
                        Move-Item -LiteralPath "$file.part" -Destination $file -Force
                        break
                    }
                }
                if(!(Test-Path -LiteralPath $file) -or (Get-AlgoFileDigest $file) -ne $hash){throw "Download or hash verification failed: $name"}
            }
            # gcc-libs is an empty metapackage. All runtime libraries are individually pinned.
            if($name -notlike 'mingw-w64-ucrt-x86_64-gcc-libs-*'){
                & tar.exe -xf $file -C $expand --strip-components 1 ucrt64
                if($LASTEXITCODE -ne 0){throw "Extraction requires Windows tar.exe with zstd support: $name"}
            }
        }
        foreach($item in $bins) {
            if(!(Test-Path -LiteralPath (Join-Path $expand $item))){throw "Incomplete toolchain: $item"}
        }
        if((Resolve-Path -LiteralPath $expand).Path -ne [IO.Path]::GetFullPath($expand) -or
           !$expand.StartsWith($base+'\extract-',[StringComparison]::OrdinalIgnoreCase) -or
           $toolchain -ne (Join-Path $base 'cpp')) {throw 'Unexpected toolchain paths.'}
        foreach($dir in @($ProjectRoot,(Join-Path $ProjectRoot 'build'),$base,$expand,$toolchain)){
            if((Test-Path -LiteralPath $dir) -and ((Get-Item -LiteralPath $dir -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)){throw "Linked build directory: $dir"}
        }
        if(Test-Path -LiteralPath $toolchain) {
            if((Resolve-Path -LiteralPath $toolchain).Path -ne $toolchain){throw 'Unexpected cached toolchain path.'}
            $previous=Join-Path $base ('previous-'+[Guid]::NewGuid().ToString('N'))
            Move-Item -LiteralPath $toolchain -Destination $previous
        }
        Move-Item -LiteralPath $expand -Destination $toolchain
        [IO.File]::WriteAllText($stamp,$signature)
    }
    $env:ALGOSTUDIO_CPP_HOME=$toolchain
    Write-Host "C++20 and GDB ready: $toolchain"
}

# Give GCC an ASCII spelling for its installation. The -no-canonical-prefixes
# option keeps it from passing a rewritten, lossy search prefix to ld.exe.
function Enter-AlgoCompilerPath {
    $original=$env:ALGOSTUDIO_CPP_HOME
    if ($original -notmatch '[^\x00-\x7f]') { return }
    $base=[IO.Path]::GetTempPath()
    if ($base -match '[^\x00-\x7f]') { $base=Join-Path $env:SystemRoot 'Temp' }
    $holder=Join-Path $base ('algostudio-build-'+[Guid]::NewGuid().ToString('N'))
    $alias=Join-Path $holder 'cpp'
    [void](New-Item -ItemType Directory -Path $holder)
    $state=@{Home=$original;Base=$base;Holder=$holder;Alias=$alias}
    try {
        [void](New-Item -ItemType Junction -Path $alias -Target $original)
        $ref=Get-Item -LiteralPath $alias -Force
        if ($ref.LinkType -ne 'Junction' -or $ref.Target -notcontains $original -or
            !(Test-Path -LiteralPath (Join-Path $alias 'bin\g++.exe'))) { throw 'Invalid temporary compiler path.' }
        $env:ALGOSTUDIO_CPP_HOME=$alias
        Write-Host 'Using a verified temporary ASCII alias for the C++ toolchain.'
        return $state
    } catch {
        Exit-AlgoCompilerPath $state
        throw
    }
}

function Exit-AlgoCompilerPath($State) {
    if (!$State) { return }
    $env:ALGOSTUDIO_CPP_HOME=$State.Home
    $holder=[IO.Path]::GetFullPath($State.Holder)
    if ((Split-Path -Leaf $holder) -notmatch '^algostudio-build-[0-9a-f]{32}$' -or
        (Split-Path -Parent $holder).TrimEnd('\') -ne $State.Base.TrimEnd('\') -or
        $State.Alias -ne (Join-Path $holder 'cpp')) { throw 'Unexpected temporary compiler path.' }
    # Do not recurse through the junction or follow the target.
    if (Test-Path -LiteralPath $State.Alias) {
        $ref=Get-Item -LiteralPath $State.Alias -Force
        if ($ref.LinkType -ne 'Junction' -or $ref.Target -notcontains $State.Home) { throw 'Unexpected temporary toolchain alias.' }
        [IO.Directory]::Delete($State.Alias,$false)
    }
    [IO.Directory]::Delete($holder,$false)
}
