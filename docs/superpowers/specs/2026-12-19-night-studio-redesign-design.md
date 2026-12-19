# Night studio redesign: design

Status: approved in conversation on 2026-12-19.

## Why

The site is the entry point for making AudioLibreLab known. Today it is plain: no image, no
hierarchy between projects, project pages that stop after one line, and notes that are hard to
find. A visitor should quickly want to try JamCapture, or find a useful practice note.

## Goals

- Home: headline "Play. Record. Practise. On Linux.", animated waveform, two buttons ("Try
  JamCapture", "Browse the notes").
- JamCapture featured: logo, screenshot, three benefits.
- Other tools in smaller cards grouped by use (play, record, practise), each with an icon and a
  plain sentence. Maturity labels stay, quieter.
- Notes: four illustrated tiles (harmony, guitar, bass, rhythm).
- Project pages: what it does, who it is for, picture if there is one, short quick start.
  JamCapture has a demo video slot, not rendered until a video is set.
- Notes pages: comfortable reading width, readable diagrams, previous/next links.
- Everywhere: dark by default, light for visitors whose system asks for it, usable on phones and
  by keyboard, no animation under `prefers-reduced-motion`, link preview metadata, footer link to
  GitHub Sponsors.

## Non-goals

- French version, blog, search, comments, new notes content.
- Changes to the `music-notes` repository.

## Anti-goals

- Trackers, or any request to a third party when a page loads.
- Claims the projects do not support: maturity and "single user" stay honest.

## Constraints

- Existing Hugo setup and GitHub Pages workflow; no theme, no Node build.
- Notes still come from `music-notes`, unchanged, with working links.
- The site deploys from `main`: merging needs the user's explicit agreement.

## Approaches

Mood:
- A. Night studio (picked): dark, warm amber and record red, like the JamCapture app. Sets off
  the logo and suits both tools and notes.
- B. Psychedelic poster: neon colours everywhere. Memorable, tiring on long notes pages.
- C. Light songbook: cream paper and ink. Good for notes, weaker for software.

Construction (builder's call): extend the current hand-written templates and stylesheet, rather
than adopt a Hugo theme (heavier, would fight the notes link handling) or a CSS framework (needs a
build step).

## Left to the builder

Exact colours (text contrast at least 4.5:1), fonts (system or self-hosted), icons and tile
drawings (inline SVG), wording, and how pages are checked.
