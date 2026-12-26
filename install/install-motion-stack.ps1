param(
    [string]$TargetDir = "C:\Users\user\video-tools",
    [switch]$IncludeBonus
)

$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null

$repos = @(
    @{ Name = "ClaudeAnimationBase"; Url = "https://github.com/JohnHeibel/ClaudeAnimationBase.git" },
    @{ Name = "pixelfx"; Url = "https://github.com/patch-gg/pixelfx.git" },
    @{ Name = "lemo-opuscar"; Url = "https://github.com/lemomo-ai/lemo-opuscar.git" },
    @{ Name = "awesome-opus5-5-videos"; Url = "https://github.com/yihui-dev/awesome-opus5-5-videos.git" },
    @{ Name = "opus-video-prompts"; Url = "https://github.com/joeseesun/opus-video-prompts.git" },
    @{ Name = "react-three-rapier"; Url = "https://github.com/pmndrs/react-three-rapier.git" },
    @{ Name = "react-postprocessing"; Url = "https://github.com/pmndrs/react-postprocessing.git" },
    @{ Name = "mcp-for-blender"; Url = "https://github.com/ahujasid/mcp-for-blender.git" },
    @{ Name = "video-shotcraft"; Url = "https://github.com/Vincentwei1021/video-shotcraft.git" }
)

if ($IncludeBonus) {
    $repos += @(
        @{ Name = "manim"; Url = "https://github.com/ManimCommunity/manim.git" }
    )
}

foreach ($r in $repos) {
    $dest = Join-Path $TargetDir $r.Name
    if (Test-Path $dest) {
        Write-Host "[skip] $($r.Name) already exists at $dest" -ForegroundColor Yellow
    } else {
        Write-Host "[clone] $($r.Name) ..." -ForegroundColor Cyan
        git clone --depth 1 $r.Url $dest
    }
}

Write-Host "`nInstalling Python audio/TTS packages..." -ForegroundColor Cyan
python -m pip install --upgrade -r (Join-Path $PSScriptRoot "..\video\requirements.txt")

Write-Host "`nDone! Run install\verify.ps1 to verify your setup." -ForegroundColor Green
