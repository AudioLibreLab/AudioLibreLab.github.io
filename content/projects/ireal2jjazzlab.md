---
title: ireal2jjazzlab
repo: https://github.com/AudioLibreLab/ireal2jjazzlab
weight: 6
maturity: experimental
use: practise
icon: chart
tagline: "Turn whole iReal Pro playlists into JJazzLab backing tracks, in one go."
audience: JJazzLab users who want to practise over the iReal Pro community playlists.
---
It converts chords, form (repeats, endings, codas), time signatures and style into native
[JJazzLab](https://www.jjazzlab.org/) songs. A playlist of about 1,460 jazz standards takes a few
seconds.

## Quick start

You need Git, curl, Node.js 18 or later, Python 3.9 or later, and JJazzLab 5.

```bash
git clone https://github.com/AudioLibreLab/ireal2jjazzlab.git
cd ireal2jjazzlab
npm install
curl -fL -o main-playlists.html https://www.irealpro.com/main-playlists/
./ireal2jjazzlab main-playlists.html ~/JJazzLab/iReal
```

Then open any song in JJazzLab with **File > Open**.
