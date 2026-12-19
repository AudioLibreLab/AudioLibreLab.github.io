---
title: Stompbox
repo: https://github.com/AudioLibreLab/stompbox
weight: 2
maturity: used
use: play
icon: pedal
tagline: "Start your whole home studio with one command, like stomping on a pedal."
audience: Linux musicians at ease with a terminal, who want the same studio setup every time.
---
This is **audio as code**: one file describes your sessions (effects, drums, looper and the cables
between them). Keep it in Git, and you can rebuild your studio on another machine.

Under the hood, systemd runs the applications and qpwgraph wires them together under PipeWire.

## Quick start

You need Go, PipeWire, qpwgraph and the applications your sessions use (Carla, Hydrogen,
SooperLooper...).

```bash
git clone https://github.com/AudioLibreLab/stompbox.git
cd stompbox
go build -o stomp ./cmd/stomp
./stomp apply       # install the sessions described in stompbox.yaml
./stomp on bossa    # start one
./stomp off         # turn everything off
```

The sessions in the repository are the author's own: adapt `stompbox.yaml` to your gear.
