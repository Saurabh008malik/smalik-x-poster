#!/bin/bash
# Tools for the voiced story reels (design/voicereel): the free Microsoft voice and the drawing library.
# Never fails the job: without them the old text reel is made.
cd "$(dirname "$0")/.." || exit 0
pip install -q edge-tts numpy || echo "::warning::voice tools not installed"
(cd design/voicereel && npm install --silent --no-audit --no-fund) || echo "::warning::drawing library not installed"
exit 0
