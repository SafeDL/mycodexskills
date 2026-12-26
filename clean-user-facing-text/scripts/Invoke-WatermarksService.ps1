#requires -Version 7.0
# Optional curl client. Local editing and Unicode inspection do not call this file.
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('Health','Capabilities','Inspect','Detect','Clean')]
    [string]$Action,
    [string]$Path,
    [string]$OutputPath,
    [hashtable]$Options = @{},
    [switch]$AllowRemote
)

$ErrorActionPreference = 'Stop'
$service = $env:WATERMARKS_SERVICE_URL
if (-not $service) { $service = 'http://127.0.0.1:8765' }
$uri = [uri]$service
if (-not $uri.IsAbsoluteUri -or $uri.Scheme -notin 'http','https' -or
    $uri.UserInfo -or $uri.Query -or $uri.Fragment) {
    throw 'Expected an HTTP(S) base URL without credentials, query or fragment.'
}
$local = $uri.Host -in '127.0.0.1','localhost','[::1]'
if (-not $local -and ($uri.Scheme -ne 'https' -or -not $AllowRemote)) {
    throw 'Remote service access requires HTTPS and an authorized -AllowRemote request.'
}
$baseUrl = $uri.AbsoluteUri.TrimEnd('/')
$curlPath = (Get-Command curl -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$curlArgs = @('-q', '--silent', '--show-error', '--globoff', '--connect-timeout', '2',
              '--write-out', '\n%{http_code}')
if ($local) { $curlArgs += @('--noproxy', '*') }
if ($env:WATERMARKS_SERVER_API_KEY) {
    if ($env:WATERMARKS_SERVER_API_KEY -match '[\r\n]') { throw 'Invalid API key.' }
    # curl 8.3+ imports the token from the environment without placing it on argv.
    $curlArgs += @('--variable','%WATERMARKS_SERVER_API_KEY',
                   '--expand-header','Authorization: Bearer {{WATERMARKS_SERVER_API_KEY}}')
}

function Invoke-WatermarksRequest([string]$Endpoint, [hashtable]$Payload) {
    $limit = if ($Endpoint -eq 'health') { 5 } elseif ($Endpoint -eq 'clean') { 600 } else { 120 }
    $params = $curlArgs + @('--max-time', $limit, "$baseUrl/$Endpoint")
    if ($null -eq $Payload) {
        $response = & $curlPath @params
    } else {
        $response = ConvertTo-Json -InputObject $Payload -Depth 12 -Compress |
            & $curlPath @params --header 'Content-Type: application/json' --data-binary '@-'
    }
    if ($LASTEXITCODE -ne 0) { throw "Service /$Endpoint failed (curl exit $LASTEXITCODE)." }
    $lines = @($response)
    if ($lines[-1] -ne '200') { throw "Service /$Endpoint returned HTTP $($lines[-1])." }
    $result = ($lines[0..($lines.Length - 2)] -join [Environment]::NewLine) | ConvertFrom-Json -AsHashtable
    if ($null -eq $result -or ($result.Contains('ok') -and $result.ok -ne $true)) {
        throw "Invalid service result from /$Endpoint."
    }
    return $result
}

$health = Invoke-WatermarksRequest 'health' $null
if ($health.ok -ne $true) { throw 'Watermarks service health check failed.' }
if ($Action -eq 'Health') { return $health }
if ($Action -eq 'Capabilities') { return Invoke-WatermarksRequest 'capabilities' $null }
if (-not $Path) { throw 'Supply the input file with -Path.' }
$file = Get-Item -LiteralPath $Path
if ($file -isnot [System.IO.FileInfo]) { throw 'Expected a regular input file.' }
$payload = @{name = $file.Name; file = [Convert]::ToBase64String([IO.File]::ReadAllBytes($file.FullName))}
if ($Action -ne 'Clean') {
    if ($Options.Count -or $OutputPath) { throw 'Options and OutputPath apply only to Clean.' }
    return Invoke-WatermarksRequest $Action.ToLowerInvariant() $payload
}

if (-not $OutputPath) { throw 'Clean requires a new -OutputPath.' }
$destination = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputPath)
if (Test-Path -LiteralPath $destination) { throw 'Use a new output file. Existing paths are protected.' }
$settings = @{keep_non_ai_metadata = $true; also_layer_a_text = $false; normalize_spaces = $false}
if ($file.Extension -eq '.pdf') {
    $settings.deep_images = 'never'
    $settings.clean_attachments = 'never'
}
foreach ($key in $Options.Keys) { $settings[$key] = $Options[$key] }
$payload.options = $settings
$result = Invoke-WatermarksRequest 'clean' $payload
if ($result.ok -ne $true -or -not $result.Contains('cleaned') -or $null -eq $result.report) {
    throw 'Incomplete response. No output written.'
}
$bytes = [Convert]::FromBase64String($result.cleaned)
if ($file.Length -gt 0 -and $bytes.Length -eq 0) { throw 'Unexpected empty output.' }
$stream = [IO.File]::Open($destination, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
$result.Remove('cleaned')
$result['output'] = $destination
return $result
