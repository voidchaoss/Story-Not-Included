#!/usr/bin/env bash
# One-time setup for a machine: Python tools, the animation compositor and the cutout model. All free. Safe to run again.
#   bash scripts/setup.sh            everything needed for a film
#   bash scripts/setup.sh --rank     also the model that ranks sounds by how they sound (about 750 MB)
#   bash scripts/setup.sh --3d       also Blender as a Python module, for 3D props (about 400 MB)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; export VIDEO_HOME="${VIDEO_HOME:-$HOME/.cache/video-studio}"; mkdir -p "$VIDEO_HOME/models"
[ -x "$VIDEO_HOME/venv/bin/python" ] || python3 -m venv "$VIDEO_HOME/venv"
PIP="$VIDEO_HOME/venv/bin/python -m pip install -q --disable-pip-version-check"
$PIP numpy scipy pillow opencv-python-headless uharfbuzz fonttools soundfile pyloudnorm librosa duckdb pyarrow requests onnxruntime tokenizers faster-whisper
command -v ffmpeg >/dev/null || { [ "$(id -u)" = 0 ] && apt-get update -qq && apt-get install -y -qq ffmpeg >/dev/null; } || { echo "Please install ffmpeg"; exit 1; }
if ! grep -q avx2 /proc/cpuinfo 2>/dev/null; then echo "WARNING: this processor has no AVX2, so the bundled compositor cannot run here. See references/engine.md, 'If the engine cannot run'."
elif [ ! -f "$VIDEO_HOME/compositor.so" ] || [ "$HERE/engine/compositor.cpp" -nt "$VIDEO_HOME/compositor.so" ]; then
  command -v g++ >/dev/null || { [ "$(id -u)" = 0 ] && apt-get update -qq && apt-get install -y -qq g++ >/dev/null; }
  g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC "$HERE/engine/compositor.cpp" -o "$VIDEO_HOME/compositor.so"
fi
get(){ [ -s "$2" ] || { curl -sSfL --retry 3 -o "$2.part" "$1" && mv "$2.part" "$2"; }; }
get https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx "$VIDEO_HOME/models/cutout.onnx"
for a in "$@"; do case "$a" in
  --rank) mkdir -p "$VIDEO_HOME/models/clap/onnx"; H=https://huggingface.co/Xenova/larger_clap_general/resolve/main
          for f in tokenizer.json onnx/audio_model.onnx onnx/text_model.onnx; do get "$H/$f" "$VIDEO_HOME/models/clap/$f" & done; wait;;
  --3d)   [ -x "$VIDEO_HOME/blender/bin/python" ] || python3 -m venv "$VIDEO_HOME/blender"; "$VIDEO_HOME/blender/bin/python" -m pip install -q --disable-pip-version-check bpy;;
esac; done
echo "Ready. Run the tools with: $VIDEO_HOME/venv/bin/python"
