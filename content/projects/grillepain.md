---
title: grillepain
repo: https://github.com/AudioLibreLab/grillepain
weight: 5
maturity: experimental
use: practise
icon: toast
tagline: "It toasts you if you step outside the chart: find out what your solos really play on each chord."
audience: guitarists learning to improvise on jazz and blues changes.
---
Grillepain listens to a solo recorded with [JamCapture](JamCapture.md) and reports the notes you
played on each chord, your guide tones and target notes, and your timing.

The name is a French pun: a *grille* is a chord chart, and a *grille-pain* is a toaster.

## Quick start

It is a prototype: a Python script, with documentation in French. You need Git, FFmpeg and
[uv](https://docs.astral.sh/uv/), which fetches the Python packages. Replace `take.mkv` with your
JamCapture recording, and the grid with your chords:

```bash
git clone https://github.com/AudioLibreLab/grillepain.git
cd grillepain
uv run --with librosa solo_analyzer.py take.mkv --grid "C7|F7|C7|C7|F7|F7|C7|A7|Dm7|G7|C7 A7|Dm7 G7"
```
