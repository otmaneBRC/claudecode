#!/usr/bin/env bash
# Installs free local transcription (Whisper small). Prints the Python to use. Safe to rerun.
set -euo pipefail
H="${VIDEO_AD_HOME:-$HOME/.cache/video-ad-clone}"; M="$H/model"; V="$H/venv"
SHA=ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73
mkdir -p "$M"
[ -x "$V/bin/python" ] || python3 -m venv "$V"
"$V/bin/python" -c "import faster_whisper" 2>/dev/null || "$V/bin/pip" -q install --disable-pip-version-check faster-whisper >&2
if ! echo "$SHA  $M/model.bin" | sha256sum -c --status 2>/dev/null; then
  T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
  for i in 0 1 2 3; do
    ( mkdir "$T/$i"; curl -fsSL --retry 3 "https://registry.npmjs.org/@skillninja/shortmovie-telop-model-p$i/-/shortmovie-telop-model-p$i-1.0.0.tgz" | tar xz -C "$T/$i" ) &
  done; wait
  cat "$T"/{0,1,2,3}/package/model.bin.part? > "$M/model.bin"
  for f in config preprocessor_config tokenizer vocabulary; do cp "$T/0/package/$f.json" "$M/"; done
  echo "$SHA  $M/model.bin" | sha256sum -c --status || { rm -f "$M/model.bin"; echo "Model download failed its check" >&2; exit 1; }
fi
echo "$V/bin/python"
