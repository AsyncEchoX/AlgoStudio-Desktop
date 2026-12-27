# Publish aggregate counts without recording host, username, output streams or JVM properties.
function Write-TestSummary {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$ProjectRoot,[Parameter(Mandatory)][string]$Target)
    $lines=[Collections.Generic.List[string]]::new()
    $lines.Add((@('module','suite','tests','skipped','failures','errors') -join [char]9))
    $total=0
    $unverified=0
    foreach($module in @('algo-debugger','algo-library','algo-renderer','algo-storage','algo-tests')) {
        $reports=@(Get-ChildItem -LiteralPath "$ProjectRoot\$module\build\test-results\test" -File -Filter 'TEST-*.xml' | Sort-Object Name)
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
