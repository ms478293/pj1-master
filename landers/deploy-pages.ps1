<#
  deploy-pages.ps1 — Deploy the 50 EMD landers to Cloudflare Pages and wire all
  50 .com domains to them. Serverless: NEVER touches the privatejetone.vip VPS.

  ONE Pages project (pj1-emd-landers) serves all 50 sites; a Pages Functions
  middleware maps the incoming Host -> /<domain>/index.html so each domain shows
  its own lander. Each domain is attached as a Pages custom domain (CF auto-
  creates the proxied CNAME; email-routing MX/TXT records are left untouched).

  REQUIRES a Cloudflare API token with:
    - Account > Cloudflare Pages : Edit
    - Zone    > DNS             : Edit   (all zones)
  Put it in jet\deploy\.env.cloudflare.local as CF_PAGES_TOKEN=... (falls back to
  CF_API_TOKEN). Run:  powershell -ExecutionPolicy Bypass -File .\deploy-pages.ps1
  Add -WhatIf to dry-run (no deploy, no DNS writes).
#>
param([switch]$WhatIf)
$ErrorActionPreference = "Stop"
$ACCOUNT = "d4e6eac414ad382a2de837fd7bd77a43"
$PROJECT = "pj1-emd-landers"
$root    = "D:\PJ1-MASTER\landers"
$pub     = Join-Path $root ".publish"

# --- token ---
$envf = Get-Content "D:\PJ1-MASTER\jet\deploy\.env.cloudflare.local"
function Get-EnvVal($lines, $key) {
  $m = $lines | Where-Object { $_ -match "^\s*$key=" } | Select-Object -First 1
  if ($m) { return ($m -replace "^\s*$key=", "").Trim() }
  return $null
}
$tok = Get-EnvVal $envf 'CF_PAGES_TOKEN'
if (-not $tok) { $tok = Get-EnvVal $envf 'CF_API_TOKEN' }
if (-not $tok) { throw "No CF token found in .env.cloudflare.local" }
$H = @{ "Authorization" = "Bearer $tok"; "Content-Type" = "application/json" }

# --- 1. assemble a clean publish dir: the 50 *.com folders + functions/ ---
if (Test-Path $pub) { Remove-Item $pub -Recurse -Force }
New-Item -ItemType Directory -Force -Path $pub | Out-Null
$domains = Get-ChildItem $root -Directory | Where-Object { $_.Name -like '*.com' } | Select-Object -ExpandProperty Name
Write-Host ("Domains found: " + $domains.Count)
foreach ($d in $domains) { Copy-Item (Join-Path $root $d) (Join-Path $pub $d) -Recurse -Force }

# Pages Functions middleware: rewrite Host -> /<apex>/index.html (www -> apex)
New-Item -ItemType Directory -Force -Path (Join-Path $pub "functions") | Out-Null
@'
export async function onRequest(context) {
  const { request, env, next } = context;
  const url = new URL(request.url);
  const host = (request.headers.get("host") || "").toLowerCase().replace(/^www\./, "");
  // Only rewrite "site root" requests; let real asset paths fall through.
  if (url.pathname === "/" || url.pathname === "") {
    const target = new URL(request.url);
    target.pathname = `/${host}/index.html`;
    const res = await env.ASSETS.fetch(new Request(target, request));
    if (res.status !== 404) return res;
  }
  return next();
}
'@ | Set-Content -Path (Join-Path $pub "functions\_middleware.js") -Encoding utf8

if ($WhatIf) { Write-Host "[WhatIf] Would deploy $($domains.Count) sites + attach custom domains. Stopping."; return }

# --- 2. ensure the Pages project exists ---
$env:CLOUDFLARE_API_TOKEN  = $tok
$env:CLOUDFLARE_ACCOUNT_ID = $ACCOUNT
$exists = $false
try { Invoke-RestMethod -Uri "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/pages/projects/$PROJECT" -Headers $H | Out-Null; $exists = $true } catch {}
if (-not $exists) {
  $body = @{ name = $PROJECT; production_branch = "main" } | ConvertTo-Json
  Invoke-RestMethod -Method POST -Uri "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/pages/projects" -Headers $H -Body $body | Out-Null
  Write-Host "Created Pages project $PROJECT"
}

# --- 3. deploy static assets via wrangler ---
Write-Host "Deploying to Cloudflare Pages..."
npx --yes wrangler@latest pages deploy $pub --project-name $PROJECT --branch main --commit-dirty=true
if ($LASTEXITCODE -ne 0) { throw "wrangler pages deploy failed ($LASTEXITCODE)" }

# --- 4. attach each domain (apex + www) as a Pages custom domain ---
# Removes the placeholder apex A record first so CF can flatten the CNAME.
# MX/TXT (email routing) and unrelated records are left intact.
foreach ($d in $domains) {
  try {
    $zid = (Invoke-RestMethod -Uri "https://api.cloudflare.com/client/v4/zones?name=$d" -Headers $H).result[0].id
    $recs = (Invoke-RestMethod -Uri "https://api.cloudflare.com/client/v4/zones/$zid/dns_records?type=A&name=$d" -Headers $H).result
    foreach ($r in $recs) {
      if ($r.content -eq "192.0.2.1") {
        Invoke-RestMethod -Method DELETE -Uri "https://api.cloudflare.com/client/v4/zones/$zid/dns_records/$($r.id)" -Headers $H | Out-Null
        Write-Host "  $d : removed placeholder A"
      }
    }
    foreach ($name in @($d, "www.$d")) {
      $b = @{ name = $name } | ConvertTo-Json
      try {
        Invoke-RestMethod -Method POST -Uri "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/pages/projects/$PROJECT/domains" -Headers $H -Body $b | Out-Null
        Write-Host "  $name : attached"
      } catch {
        $msg = $_.ErrorDetails.Message
        if ($msg -match "already") { Write-Host "  $name : already attached" } else { Write-Host "  $name : ATTACH ERR -> $msg" }
      }
    }
  } catch {
    Write-Host "  $d : ZONE ERR -> $($_.Exception.Message)"
  }
}
Write-Host "`nDone. Custom-domain TLS provisions in ~1-5 min per domain."
Write-Host "Spot check:  curl -I https://getaprivatejet.com"
