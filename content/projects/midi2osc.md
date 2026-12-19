---
title: midi2osc
repo: https://github.com/AudioLibreLab/midi2osc
weight: 4
maturity: experimental
use: play
icon: midi
tagline: "Control your audio software with your feet: a MIDI foot controller switches effects on and off."
audience: musicians with a MIDI foot controller and software that accepts OSC over TCP, such as Carla.
---
Each button of the controller sends a MIDI message; midi2osc turns it into the OSC commands you
choose.

## Quick start

You need Go, and JACK (or PipeWire's JACK support) with its development files. Describe your buttons in a file, here `pedals.yaml`:

```yaml
osc_target: "osc.tcp://localhost:22752"
mappings:
  - cc: 100
    value: 1
    actions:
      - path: "/Carla_Patchbay_4/0/set_active"
        type: "i"
        value: 1
```

Then build and run:

```bash
git clone https://github.com/AudioLibreLab/midi2osc.git
cd midi2osc
go build
./midi2osc -config pedals.yaml
```
