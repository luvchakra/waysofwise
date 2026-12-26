#!/bin/bash
# One-time setup on a fresh container (about a minute).
set -e
cd "$(dirname "$0")"
pip install -q kokoro-onnx==0.4.7 edge-tts soundfile pycairo scipy pillow numpy 2>&1 | grep -v WARNING || true
mkdir -p models ~/.fonts
[ -f models/kokoro-v1.0.onnx ] || curl -sL -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f models/voices-v1.0.bin ] || curl -sL -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
for f in ofl/yatraone/YatraOne-Regular.ttf ofl/kalam/Kalam-Regular.ttf ofl/kalam/Kalam-Bold.ttf "ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf"; do
  n=$(basename "$f"); [ -f ~/.fonts/"$n" ] || curl -sfL -o ~/.fonts/"$n" "https://raw.githubusercontent.com/google/fonts/main/$f"
done
fc-cache -f >/dev/null
echo "setup ok"
