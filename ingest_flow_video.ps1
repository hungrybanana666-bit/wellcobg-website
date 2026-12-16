param(
  [Parameter(Mandatory=$true)][string]$VideoPath,
  [int]$Fps = 18,
  [int]$MaxWidth = 1280,
  [int]$Quality = 78
)

$siteDir   = "C:\Users\Dominic\Documents\Claude\Projects\bangladesh project\wellcobg-website"
$framesDir = Join-Path $siteDir "assets\frames"
New-Item -ItemType Directory -Force -Path $framesDir | Out-Null
Get-ChildItem $framesDir -Filter "frame_*.webp" | Remove-Item -Force -ErrorAction SilentlyContinue

# Extract smooth WebP frame sequence for Apple/Awwwards canvas scroll-scrubbing
ffmpeg -y -i $VideoPath -vf "fps=$Fps,scale=${MaxWidth}:-2:flags=lanczos" -c:v libwebp -quality $Quality -compression_level 5 (Join-Path $framesDir "frame_%03d.webp")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$files = Get-ChildItem $framesDir -Filter "frame_*.webp" | Sort-Object Name | ForEach-Object { "assets/frames/" + $_.Name }
$manifest = @{ count = $files.Count; frames = $files } | ConvertTo-Json -Depth 3
Set-Content -Path (Join-Path $framesDir "manifest.json") -Value $manifest -Encoding UTF8

$totalMB = [math]::Round(((Get-ChildItem $framesDir -Filter "frame_*.webp" | Measure-Object -Property Length -Sum).Sum / 1MB), 2)
Write-Host "SUCCESS: Extracted $($files.Count) WebP frames ($totalMB MB total) -> $framesDir"
