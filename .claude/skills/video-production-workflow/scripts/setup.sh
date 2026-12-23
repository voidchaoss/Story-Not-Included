#!/usr/bin/env bash
# One-time setup for a machine: Python tools, the animation compositor, the cutout model and the index of free photographs. All free. Safe to run again.
#   bash scripts/setup.sh            everything needed for a film
#   bash scripts/setup.sh --rank     also the model that ranks sounds by how they sound (about 750 MB)
#   bash scripts/setup.sh --voice    also the built-in narrator (about 12 GB on disk, needs 8 GB of memory)
#   bash scripts/setup.sh --music    also the built-in composer (12 GB more next to the narrator, 18 GB alone, needs 14 GB of memory)
#   bash scripts/setup.sh --quick    also the small, fast voice for weak machines and drafts (about 350 MB)
#   bash scripts/setup.sh --3d       also Blender as a Python module (about 1 GB). Last resort only: see references/images.md 4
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
"$VIDEO_HOME/venv/bin/python" "$HERE/images.py" index || echo "The photo index is not complete. Run images.py index again later."
room(){   # what is already here counts, so that a broken-off setup can go on
  local free got; free=$(df -Pk "$VIDEO_HOME" | awk 'NR==2{print int($4/1048576)}'); got=$({ du -skc "$VIDEO_HOME/ai" "$VIDEO_HOME/ai-music" "$VIDEO_HOME/models/$3" 2>/dev/null || true; } | awk 'END{print int($1/1048576)}')
  [ $((free + got)) -ge "$1" ] || { echo "Only $free GB of disk free, $2 needs about $(($1 - got)) GB."; exit 1; }; }
ai(){   # PyTorch and friends live apart from the video tools. The small processor-only build first, the standard one if that site is blocked.
  [ -x "$VIDEO_HOME/ai/bin/python" ] || python3 -m venv "$VIDEO_HOME/ai"; AIP="$VIDEO_HOME/ai/bin/python -m pip install -q --no-cache-dir --disable-pip-version-check"
  "$VIDEO_HOME/ai/bin/python" -c "import torch, torchaudio" 2>/dev/null || $AIP --retries 1 torch torchaudio --index-url https://download.pytorch.org/whl/cpu 2>/dev/null || $AIP torch torchaudio
  $AIP "transformers==4.57.3" "huggingface-hub<1" onnxruntime soundfile scipy librosa pyloudnorm faster-whisper
}
model(){ local n; for n in 1 2 3 4; do   # a big download may break off. It goes on where it stopped
    [ -f "$VIDEO_HOME/models/$2/.done" ] && return; HF_HUB_DISABLE_XET=1 "$VIDEO_HOME/ai/bin/hf" download "$1" --local-dir "$VIDEO_HOME/models/$2" >/dev/null 2>"$VIDEO_HOME/download.log" && touch "$VIDEO_HOME/models/$2/.done" || sleep $((n * n * 10)); done
  [ -f "$VIDEO_HOME/models/$2/.done" ] || { echo "Could not download $1:"; tail -3 "$VIDEO_HOME/download.log"; exit 1; }; }
for a in "$@"; do case "$a" in
  --voice) [ -f "$VIDEO_HOME/models/voice/.done" ] || room 13 "the narrator" voice; ai; $AIP qwen-tts; model Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign voice
          get https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM/resolve/main/voxceleb_resnet34_LM.onnx "$VIDEO_HOME/models/speaker.onnx"
          [ -d "$VIDEO_HOME/models/naturalness" ] || git -c advice.detachedHead=false clone -q --depth 1 --branch v1.2.0 https://github.com/tarepan/SpeechMOS.git "$VIDEO_HOME/models/naturalness"
          mkdir -p "$VIDEO_HOME/models/hub/checkpoints"; get https://github.com/tarepan/SpeechMOS/releases/download/v1.0.0/utmos22_strong_step7459_v1.pt "$VIDEO_HOME/models/hub/checkpoints/utmos22_strong_step7459_v1.pt";;
  --music) [ -f "$VIDEO_HOME/models/music/.done" ] || room 19 "the composer" music; ai; [ -d "$VIDEO_HOME/ai-music/diffusers" ] || $AIP --target "$VIDEO_HOME/ai-music" diffusers==0.43.0 transformers==5.27.1 2>/dev/null; model ACE-Step/acestep-v15-xl-turbo-diffusers music;;
  --quick) ai; $AIP kokoro-onnx; K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; get $K/kokoro-v1.0.onnx "$VIDEO_HOME/models/quick.onnx"; get $K/voices-v1.0.bin "$VIDEO_HOME/models/quick-voices.bin";;
  --rank) mkdir -p "$VIDEO_HOME/models/clap/onnx"; H=https://huggingface.co/Xenova/larger_clap_general/resolve/main
          for f in tokenizer.json onnx/audio_model.onnx onnx/text_model.onnx; do get "$H/$f" "$VIDEO_HOME/models/clap/$f" & done; wait;;
  --3d)   [ -x "$VIDEO_HOME/blender/bin/python" ] || python3 -m venv "$VIDEO_HOME/blender"; "$VIDEO_HOME/blender/bin/python" -m pip install -q --disable-pip-version-check bpy;;
esac; done
echo "Ready. Run the tools with: $VIDEO_HOME/venv/bin/python"
