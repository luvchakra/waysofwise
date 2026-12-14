#!/bin/bash
# GitHub runner setup for The Ways of Science renders (sci-render.yml): Python packages, Kokoro voice model, fonts.
set -e
cd "$(dirname "$0")"
pip install -q kokoro-onnx edge-tts soundfile pycairo scipy pillow numpy praat-parselmouth
mkdir -p models ~/.fonts
[ -f models/kokoro-v1.0.onnx ] || curl -sfL -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f models/voices-v1.0.bin ] || curl -sfL -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
for f in ofl/yatraone/YatraOne-Regular.ttf ofl/kalam/Kalam-Regular.ttf ofl/kalam/Kalam-Bold.ttf "ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf"; do
  n=$(basename "$f"); [ -f ~/.fonts/"$n" ] || curl -sfL -o ~/.fonts/"$n" "https://raw.githubusercontent.com/google/fonts/main/$f"
done
fc-cache -f >/dev/null
echo "setup ok"
