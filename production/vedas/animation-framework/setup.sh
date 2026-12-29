#!/usr/bin/env bash
# One-time setup for the Baba & Baby renderer (cloud session or laptop).
set -e
cd "$(dirname "$0")"
pip install -q cairosvg numpy pillow kokoro-onnx soundfile edge-tts certifi scipy
# optional, for pronunciation tests: pip install faster-whisper
mkdir -p models
[ -f models/kokoro-v1.0.onnx ] || curl -sSL -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f models/voices-v1.0.bin ] || curl -sSL -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
mkdir -p ~/.fonts && cp assets/fonts/*.ttf ~/.fonts/ && fc-cache -f     # signs and labels inside the drawings use these
command -v ffmpeg >/dev/null || (apt-get update -q && apt-get install -y -q ffmpeg)
echo "ready"
