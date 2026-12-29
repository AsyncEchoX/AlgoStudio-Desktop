# Publish aggregate counts without recording host, username, output streams or JVM properties.
function Write-TestSummary {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$ProjectRoot,[Parameter(Mandatory)][string]$Target)
    $lines=[Collections.Generic.List[string]]::new()
    $lines.Add((@('module','suite','tests','skipped','failures','errors') -join [char]9))
    $total=0
    $unverified=0
    # Match the Java test projects in this checkout. Discover from sources, not
    # build output, so a missing test-results directory cannot hide a module.
    $projects = Get-ChildItem -LiteralPath $ProjectRoot -Directory -Filter 'algo-*' | Sort-Object Name
    foreach ($project in $projects) {
        $sources = Join-Path $project.FullName 'src/test/java'
        if (!(Test-Path -LiteralPath $sources -PathType Container)) { continue }
        if (!(Get-ChildItem -LiteralPath $sources -File -Recurse -Filter '*.java' | Select-Object -First 1)) { continue }
        $module = $project.Name
        $results = Join-Path $project.FullName 'build/test-results/test'
        $reports = @(Get-ChildItem -LiteralPath $results -File -Filter 'TEST-*.xml' -ErrorAction Stop | Sort-Object Name)
        if (!$reports.Count) { throw "No JUnit report found for $module" }
        foreach($report in $reports) {
            $xml=[Xml.XmlDocument]::new()
            $xml.XmlResolver=$null
            $xml.Load($report.FullName)
            $suite=$xml.DocumentElement
            if ($suite.LocalName -ne 'testsuite') { throw "Invalid JUnit report in $module" }
            $label=$suite.GetAttribute('name')
            $n=[int]$suite.GetAttribute('tests')
            $s=[int]$suite.GetAttribute('skipped')
            $f=[int]$suite.GetAttribute('failures')
            $e=[int]$suite.GetAttribute('errors')
            $total+=$n
            $unverified+=$s+$f+$e
            $lines.Add((@($module,$label,$n,$s,$f,$e) -join [char]9))
        }
    }
    [IO.File]::WriteAllLines($Target,$lines,[Text.UTF8Encoding]::new($false))
    Write-Host "JUnit: $total tests across $($lines.Count-1) suites; $unverified skipped or unsuccessful."
    if ($unverified -or !$total) { throw 'At least one release check is missing or failed.' }
}
