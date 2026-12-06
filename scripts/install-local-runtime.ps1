$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$downloadRoot = Join-Path $projectRoot 'target\runtime-download'
$runtimeRoot = Join-Path $projectRoot 'target\runtime'
$mysqlArchive = Join-Path $downloadRoot 'mysql.zip'
$tomcatArchive = Join-Path $downloadRoot 'tomcat.zip'
if (-not (Test-Path $mysqlArchive)) { throw 'Download the MySQL 8.4.13 Windows ZIP from the official MySQL site into target/runtime-download/mysql.zip.' }
if (-not (Test-Path $tomcatArchive)) { throw 'Download the Apache Tomcat 10.1.62 Windows ZIP from tomcat.apache.org into target/runtime-download/tomcat.zip.' }
New-Item -ItemType Directory -Force -Path $runtimeRoot | Out-Null
Expand-Archive -LiteralPath $mysqlArchive -DestinationPath $runtimeRoot -Force
Expand-Archive -LiteralPath $tomcatArchive -DestinationPath $runtimeRoot -Force
$serverConfig = Join-Path $runtimeRoot 'apache-tomcat-10.1.62\conf\server.xml'
$serverXml = Get-Content -Raw $serverConfig
$serverXml = $serverXml.Replace('<Server port="8005" shutdown="SHUTDOWN">','<Server port="18005" shutdown="SHUTDOWN">')
$serverXml = $serverXml.Replace('<Connector port="8080" protocol="HTTP/1.1"','<Connector port="8090" protocol="HTTP/1.1"')
Set-Content -LiteralPath $serverConfig -Value $serverXml -Encoding UTF8
Write-Host 'MySQL and Tomcat runtime archives extracted under target/runtime.'
