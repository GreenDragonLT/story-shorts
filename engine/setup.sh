#!/bin/bash
# One-time setup per fresh session: Python libs + Kokoro voice model (from GitHub releases).
set -e
pip install --break-system-packages -q kokoro-onnx soundfile scipy pycairo pillow >/dev/null 2>&1 || true
TTS=${TTS_DIR:-$HOME/tts}; mkdir -p "$TTS"
[ -s "$TTS/kokoro.onnx" ] || curl -sSL -o "$TTS/kokoro.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s "$TTS/voices.bin" ]  || curl -sSL -o "$TTS/voices.bin"  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
python3 -c "import kokoro_onnx, cairo, scipy, soundfile; print('setup ok')"
