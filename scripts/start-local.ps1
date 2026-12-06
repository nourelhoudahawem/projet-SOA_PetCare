$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$mysqlRoot = Join-Path $projectRoot 'target\runtime\mysql-8.4.13-winx64'
$tomcatRoot = Join-Path $projectRoot 'target\runtime\apache-tomcat-10.1.62'
$dataRoot = Join-Path $projectRoot '.local\mysql-data'
$mysqlPort = 3307

function Set-LocalJavaHome {
    if ($env:JAVA_HOME -and (Test-Path (Join-Path $env:JAVA_HOME 'bin\java.exe'))) { return }

    $javaInstallRoot = Join-Path ([Environment]::GetFolderPath('ProgramFiles')) 'Java'
    $installedJdks = Get-ChildItem $javaInstallRoot -Directory -Filter 'jdk-*' -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Name -match '^jdk-(\d+)' -and [int]$Matches[1] -ge 17 -and (Test-Path (Join-Path $_.FullName 'bin\java.exe'))) {
            [pscustomobject]@{ Path = $_.FullName; Major = [int]$Matches[1] }
        }
    } | Sort-Object Major, Path -Descending
    if ($installedJdks) { $env:JAVA_HOME = $installedJdks[0].Path }

    if (-not $env:JAVA_HOME -or -not (Test-Path (Join-Path $env:JAVA_HOME 'bin\java.exe'))) {
        throw 'A JDK is required to start Tomcat. Install Java 17 or later, set JAVA_HOME, and run this script again.'
    }
}

Set-LocalJavaHome

function Test-LocalPort([int]$Port) {
    $client = [System.Net.Sockets.TcpClient]::new()
    try {
        $pending = $client.BeginConnect('127.0.0.1', $Port, $null, $null)
        if (-not $pending.AsyncWaitHandle.WaitOne(500)) { return $false }
        $client.EndConnect($pending)
        return $true
    } catch { return $false }
    finally { $client.Dispose() }
}

if (-not (Test-Path (Join-Path $mysqlRoot 'bin\mysqld.exe'))) { throw 'MySQL runtime not found. See README local setup.' }
if (-not (Test-Path (Join-Path $tomcatRoot 'bin\startup.bat'))) { throw 'Tomcat 10.1 runtime not found. See README local setup.' }
$serverConfig = Join-Path $tomcatRoot 'conf\server.xml'
$serverXml = Get-Content -Raw $serverConfig
$serverXml = $serverXml.Replace('<Server port="8005" shutdown="SHUTDOWN">','<Server port="18005" shutdown="SHUTDOWN">')
$serverXml = $serverXml.Replace('<Connector port="8080" protocol="HTTP/1.1"','<Connector port="8090" protocol="HTTP/1.1"')
Set-Content -LiteralPath $serverConfig -Value $serverXml -Encoding UTF8
New-Item -ItemType Directory -Force -Path $dataRoot | Out-Null

$mysqlExe = Join-Path $mysqlRoot 'bin\mysqld.exe'
$mysqlClient = Join-Path $mysqlRoot 'bin\mysql.exe'
if (-not (Test-Path (Join-Path $dataRoot 'auto.cnf'))) {
    & $mysqlExe "--basedir=$mysqlRoot" "--datadir=$dataRoot" --initialize-insecure --console
    if ($LASTEXITCODE -ne 0) { throw 'MySQL data directory initialization failed.' }
}

$mysqlPidFile = Join-Path $projectRoot '.local\mysql.pid'
$ready = Test-LocalPort $mysqlPort
if ($ready) {
    $activeDataRoot = (& $mysqlClient --protocol=tcp --host=127.0.0.1 --port=$mysqlPort --user=root -N -s -e 'SELECT @@datadir' 2>$null | Out-String).Trim()
    $expectedDataRoot = [System.IO.Path]::GetFullPath($dataRoot).TrimEnd('\','/')
    $actualDataRoot = if ($activeDataRoot) { [System.IO.Path]::GetFullPath($activeDataRoot).TrimEnd('\','/') } else { '' }
    if ($LASTEXITCODE -ne 0 -or -not $actualDataRoot.Equals($expectedDataRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "Port $mysqlPort is already in use by another MySQL server. Stop it or configure a dedicated PetCare database before continuing."
    }
    $localMysqlProcess = Get-Process mysqld -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $mysqlExe } | Select-Object -First 1
    if ($localMysqlProcess) { Set-Content -LiteralPath $mysqlPidFile -Value $localMysqlProcess.Id -Encoding ASCII }
}
if (-not $ready) {
    $errorLog = Join-Path $dataRoot 'mysql-error.log'
    $mysqlProcess = Start-Process -FilePath $mysqlExe -ArgumentList @("--basedir=`"$mysqlRoot`"", "--datadir=`"$dataRoot`"", '--bind-address=127.0.0.1', "--port=$mysqlPort", '--mysqlx=0', "--log-error=`"$errorLog`"") -WindowStyle Hidden -PassThru
    Set-Content -LiteralPath $mysqlPidFile -Value $mysqlProcess.Id -Encoding ASCII
}

$ready = $false
for ($i=0; $i -lt 30; $i++) {
    $ready = Test-LocalPort $mysqlPort
    if ($ready) { break }
    Start-Sleep -Seconds 1
}
if (-not $ready) {
    $mysqlDetails = if (Test-Path $errorLog) { (Get-Content $errorLog -Tail 12 | Out-String).Trim() } else { 'No MySQL error log was created.' }
    throw "MySQL did not open port $mysqlPort. Details:`n$mysqlDetails"
}

& $mysqlClient --protocol=tcp --host=127.0.0.1 --port=$mysqlPort --user=root -e 'CREATE DATABASE IF NOT EXISTS petcare CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;'
if ($LASTEXITCODE -ne 0) { throw 'Could not create the PetCare database.' }
& $mysqlClient --protocol=tcp --host=127.0.0.1 --port=$mysqlPort --user=root -e "source $($projectRoot.Replace('\','/'))/database/petcare.sql"
if ($LASTEXITCODE -ne 0) { throw 'Could not install PetCare schema and demo data.' }

$env:PETCARE_DB_URL = "jdbc:mysql://127.0.0.1:$mysqlPort/petcare?serverTimezone=UTC"
$env:PETCARE_DB_USER = 'root'
$env:PETCARE_DB_PASSWORD = ''
$env:CATALINA_HOME = $tomcatRoot
$env:CATALINA_BASE = $tomcatRoot
$war = Join-Path $projectRoot 'target\petcare.war'
if (-not (Test-Path $war)) { throw 'target/petcare.war is missing. Run mvn package first.' }
Copy-Item -LiteralPath $war -Destination (Join-Path $tomcatRoot 'webapps\petcare.war') -Force
Start-Process -FilePath $env:ComSpec -ArgumentList @('/c', "`"$(Join-Path $tomcatRoot 'bin\startup.bat')`"") -WorkingDirectory (Join-Path $tomcatRoot 'bin') -WindowStyle Hidden
$appUrl = 'http://127.0.0.1:8090/petcare/'
$appReady = $false
for ($i=0; $i -lt 60; $i++) {
    try {
        $response = Invoke-WebRequest -Uri $appUrl -TimeoutSec 2 -UseBasicParsing
        if ($response.StatusCode -eq 200) { $appReady = $true; break }
    } catch { }
    Start-Sleep -Seconds 1
}
if (-not $appReady) {
    $catalinaLog = Get-ChildItem (Join-Path $tomcatRoot 'logs') -Filter 'catalina*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    $tomcatDetails = if ($catalinaLog) { (Get-Content $catalinaLog.FullName -Tail 25 | Out-String).Trim() } else { 'No Catalina log was created.' }
    throw "Tomcat did not serve the PetCare page at $appUrl. JAVA_HOME=$env:JAVA_HOME`n$tomcatDetails"
}
Write-Host 'PetCare stack started. Wait for Tomcat deployment, then open http://localhost:8090/petcare/'
Write-Host 'REST: http://localhost:8090/petcare/api/owners'
Write-Host 'SOAP WSDL: http://localhost:8090/petcare/soap/vaccination?wsdl'
