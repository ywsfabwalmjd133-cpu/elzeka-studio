#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${ELZEKA_TOOLS_DIR:-$HOME/video-tools}"
mkdir -p "$TARGET_DIR"

REPOS=(
  "ClaudeAnimationBase|https://github.com/JohnHeibel/ClaudeAnimationBase.git"
  "pixelfx|https://github.com/patch-gg/pixelfx.git"
  "lemo-opuscar|https://github.com/lemomo-ai/lemo-opuscar.git"
  "awesome-opus5-5-videos|https://github.com/yihui-dev/awesome-opus5-5-videos.git"
  "opus-video-prompts|https://github.com/joeseesun/opus-video-prompts.git"
  "react-three-rapier|https://github.com/pmndrs/react-three-rapier.git"
  "react-postprocessing|https://github.com/pmndrs/react-postprocessing.git"
  "mcp-for-blender|https://github.com/ahujasid/mcp-for-blender.git"
  "video-shotcraft|https://github.com/Vincentwei1021/video-shotcraft.git"
)

for entry in "${REPOS[@]}"; do
  NAME="${entry%%|*}"
  URL="${entry##*|}"
  DEST="$TARGET_DIR/$NAME"
  if [ -d "$DEST" ]; then
    echo "[skip] $NAME already exists"
  else
    echo "[clone] $NAME"
    git clone --depth 1 "$URL" "$DEST"
  fi
done

echo "Installing Python dependencies..."
python3 -m pip install --upgrade -r "$(dirname "$0")/../video/requirements.txt"
echo "Done!"
