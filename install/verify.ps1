$checks = @(
    @{ Name = "Node.js"; Cmd = "node -v" },
    @{ Name = "Python"; Cmd = "python --version" },
    @{ Name = "FFmpeg"; Cmd = "ffmpeg -version | Select-Object -First 1" },
    @{ Name = "FFprobe"; Cmd = "ffprobe -version | Select-Object -First 1" }
)

foreach ($c in $checks) {
    try {
        $out = Invoke-Expression $c.Cmd 2>&1
        Write-Host "[OK] $($c.Name): $out" -ForegroundColor Green
    } catch {
        Write-Host "[MISSING] $($c.Name)" -ForegroundColor Red
    }
}

$blender = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
if (Test-Path $blender) {
    Write-Host "[OK] Blender 5.3.1: $blender" -ForegroundColor Green
} else {
    Write-Host "[WARN] Blender not found at default path ($blender)" -ForegroundColor Yellow
}

if ($env:GEMINI_API_KEY) {
    Write-Host "[OK] GEMINI_API_KEY is configured" -ForegroundColor Green
} else {
    Write-Host "[WARN] GEMINI_API_KEY is not set" -ForegroundColor Yellow
}
