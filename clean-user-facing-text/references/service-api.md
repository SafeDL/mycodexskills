# Watermarks service API

Only use this workflow for requested service operations. The installed skill includes a client. The service runs separately. Ordinary text editing, local scoring and Unicode cleanup have no service dependency.

## Access and failure handling

Use `WATERMARKS_SERVICE_URL` or `http://127.0.0.1:8765` by default. Keep local traffic on loopback. For remote access require an authorized destination and HTTPS before sending a token or file. Use the configured `WATERMARKS_SERVER_API_KEY` as a Bearer token on every request when present, including health and capabilities. Never log tokens, print file payloads, follow redirects, or disable certificate checks.

Check `GET /health` before each inspection, detection or cleaning request. Require HTTP 200 with `ok: true`. A timeout, non-200 status, malformed response or missing dependency stops the affected service operation. Do not use manual rewriting or a local script to simulate a service result. On an outage give the failing endpoint without credentials, explain which changes were skipped and, if helpful, mention `make serve` or `docker compose up -d` in the separate service checkout. Keep completed local work distinct.

## PowerShell 7 client

Resolve `$SkillDir` to this skill directory. The client calls curl, checks health automatically and returns an object. Authenticated use requires curl 8.3+ for environment-variable import. Use `-AllowRemote` only for an authorized remote destination. Select a fresh output file. Inspect and review the first report before deciding whether to clean.

```powershell
$client = Join-Path $SkillDir 'scripts/Invoke-WatermarksService.ps1'
$cap = & $client -Action Capabilities
$before = & $client -Action Inspect -Path $SourceFile
$before.report | ConvertTo-Json -Depth 12
```

Only for an authorized change, after reviewing [format limits](metadata-cleaning.md), choose the options that cover the request. The client defaults to preserving non-AI metadata and disabling extra text cleanup and space normalization. For PDF it also skips embedded image and attachment cleanup by default.

```powershell
$settings = @{keep_non_ai_metadata = $true}
$change = & $client -Action Clean -Path $SourceFile -OutputPath $CleanCopy -Options $settings
$after = & $client -Action Inspect -Path $CleanCopy
$change.report, $after.report | ConvertTo-Json -Depth 12
```

For supported, requested detection use `& $client -Action Detect -Path $SourceFile`. Request detection before and after when applicable. A client success only verifies the API exchange. Independently validate the output file and retained content.

## HTTP contract for other hosts

Use curl directly if the client is unavailable. Apply the same health, authorization and scope rules. Pass JSON on stdin with `--data-binary @-` and `Content-Type: application/json`. Use `-q` first to avoid inherited curl settings, `--noproxy '*'` for loopback, and `--connect-timeout 2 --max-time 5` for health. When authenticated, curl 8.3+ supports `--variable '%WATERMARKS_SERVER_API_KEY' --expand-header 'Authorization: Bearer {{WATERMARKS_SERVER_API_KEY}}'`. Check transport status, HTTP status and the parsed result before writing anything.

| Method and path | Purpose |
| --- | --- |
| `GET /health` | Availability and version |
| `GET /capabilities` | Check `tools`, `scorers`, `text_detectors`, `pixel_backends` and `harnesses` |
| `GET /openapi.json` | Check deployed schema, options and advertised batch routes |
| `POST /inspect` | Returns `kind`, `suspicious` and `report`. An unknown kind is inconclusive. |
| `POST /detect` | Returns configured detector results in `detections` |
| `POST /clean` | Returns `kind`, base64 `cleaned` and `report`. Decode only a valid success response to a new file. |

POST a JSON object with `file` containing standard base64 of the file bytes and `name` containing only the original basename with the right extension. For `/clean` include `options` as a JSON object. The extension and bytes both matter. Never rename a file to force another route. On other hosts set the same conservative options explicitly. For directory or website audits use supported batch endpoints for authorized files, or the separate service's audit CLI in a verified checkout. Keep scans read-only. Audit CLI exit 0 means no actionable findings, 1 means findings, 2 means usage or refusal, and 3 means the scan was partial.

## Optional capabilities

- Use `detect_before` and `detect_after` if the relevant detector is configured. Check `text_detectors` for the requested scheme, `scorers.synthid_http` or `scorers.synthid` for image scoring. A missing detector gives no verdict. Treat MarkLLM and MarkDiffusion as research checks for matching configurations only.
- For an explicit request for server-side text rewriting, `/clean` on plain text uses `options.strategy` or the configured server strategy. The backend can require a model and may return 400 when unavailable. Check the intended processing destination, protect spans before submission, and verify `report.layer_b`. Use the local workflow for ordinary text and Unicode-only requests. Containers have a different contract.
- Service CLI examples in background materials refer to a separate installation. No server-side cleaners, detector keys or large models are bundled here.
