$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$tomcatRoot = Join-Path $projectRoot 'target\runtime\apache-tomcat-10.1.62'
if (-not $env:JAVA_HOME -or -not (Test-Path (Join-Path $env:JAVA_HOME 'bin\java.exe'))) {
    $javaInstallRoot = Join-Path ([Environment]::GetFolderPath('ProgramFiles')) 'Java'
    $installedJdk = Get-ChildItem $javaInstallRoot -Directory -Filter 'jdk-*' -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Name -match '^jdk-(\d+)' -and [int]$Matches[1] -ge 17 -and (Test-Path (Join-Path $_.FullName 'bin\java.exe'))) {
            [pscustomobject]@{ Path = $_.FullName; Major = [int]$Matches[1] }
        }
    } | Sort-Object Major, Path -Descending | Select-Object -First 1
    if ($installedJdk) { $env:JAVA_HOME = $installedJdk.Path }
}
if (-not $env:JAVA_HOME -or -not (Test-Path (Join-Path $env:JAVA_HOME 'bin\java.exe'))) {
    throw 'JAVA_HOME is unavailable, so Tomcat cannot be stopped cleanly. Set JAVA_HOME and retry.'
}
if (Test-Path (Join-Path $tomcatRoot 'bin\shutdown.bat')) {
    $env:CATALINA_HOME = $tomcatRoot
    $env:CATALINA_BASE = $tomcatRoot
    & (Join-Path $tomcatRoot 'bin\shutdown.bat')
}
$dataRoot = Join-Path $projectRoot '.local\mysql-data'
$mysqlPidFile = Join-Path $projectRoot '.local\mysql.pid'
if (Test-Path $mysqlPidFile) {
    $mysqlPid = [int](Get-Content -Raw $mysqlPidFile)
    $mysqlProcess = Get-Process -Id $mysqlPid -ErrorAction SilentlyContinue
    if ($mysqlProcess -and $mysqlProcess.ProcessName -eq 'mysqld') { Stop-Process -Id $mysqlPid }
    Remove-Item -LiteralPath $mysqlPidFile -Force
}
Write-Host 'PetCare local stack stopped.'
