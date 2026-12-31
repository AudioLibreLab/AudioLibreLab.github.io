---
title: JamCapture
repo: https://github.com/AudioLibreLab/JamCapture
weight: 1
maturity: used
use: record
icon: record
tagline: "Record your jam sessions from your browser: one click, every track, mixed for you."
audience: musicians on Linux who play along with a backing track and want to hear themselves back.
logo: img/jamcapture-logo.webp
screenshot: img/jamcapture-record.webp
screenshot_alt: "JamCapture's Record page: a large red record button, with the guitar and the mic ready"
guide: /guide/
benefits:
  - "**Every track separate.** Your instruments and the backing track, then a mix."
  - "**Any backing track.** A browser, Spotify, VLC: whatever plays through PipeWire."
  - "**From your desk or your phone.** Everything is on one web page."
# Set this when the demo video is online: a "Watch the demo" button appears.
# video: https://...
---
JamCapture records your instruments and the music you play along with as separate tracks, then
mixes them into a FLAC file. With **Auto takes**, a long session is split into one file per song.

There is also a **looper**: add an audio file as a backing track, choose a passage, slow it down
without changing its pitch, and repeat it. It helps to transcribe a solo or work on a rhythm part,
and you can record yourself over the loop.

## Quick start

It runs on Linux with PipeWire, the default sound server of recent distributions. On Ubuntu or
Debian:

```bash
sudo apt install curl ffmpeg pipewire-bin pipewire-jack
curl -fsSL https://raw.githubusercontent.com/AudioLibreLab/JamCapture/main/install.sh | bash
jamcapture serve
```

Open the address it prints, press **REC**, play, press **STOP**. Your recordings land in
`~/Audio/JamCapture/Recordings/`.

The [illustrated guide](../guide/_index.md) then has one short page for each thing you want to do.

For Fedora, Arch or an install without `sudo`, see the
[README](https://github.com/AudioLibreLab/JamCapture#install).
