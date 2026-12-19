# Night Studio Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the site livelier and lead visitors to JamCapture and the practice notes.

**Architecture:** Hand-written Hugo templates and one stylesheet, extended. Project facts live in
front matter and are read by both home and project pages. Notes order comes from the links in the
`music-notes` README, so that repository stays unchanged.

**Tech Stack:** Hugo 0.154.5, CSS, inline SVG; Python 3 standard library for checks.

**Spec:** `docs/superpowers/specs/2026-12-19-night-studio-redesign-design.md`

## Global Constraints

- No third-party request on page load, no trackers, no JavaScript, no Node build.
- Dark by default, light under `prefers-color-scheme: light`; text contrast at least 4.5:1.
- No animation under `prefers-reduced-motion: reduce`.
- `music-notes` is not modified. Maturity wording stays honest.
- Never merge to `main` (it deploys) without the user's agreement.

## Review Focus

- Phone at 360 px: no sideways page scroll, even with wide tables, code or fretboards (Task 4).
- Note linked twice in the README (fretboard): one place in the previous/next order (Task 3).
- Link to the unpublished `tools/README.md`: skipped by previous/next (Task 3).
- Light mode: logo and white diagrams stay readable (Task 4).
- Project without screenshot or video: no empty frame (Task 2).

### Task 1: Site checker

**Files:** Create `tests/check_site.py`

**Interfaces:** `python3 tests/check_site.py <built-site-dir>`; exits 1 and lists problems.

- [x] Check every HTML page: internal `href`/`src` and `#fragment` targets exist; no external
  `src`, stylesheet or iframe; every `img` has non-empty `alt`; exactly one `h1`; `og:title`,
  `og:description`, `og:image` present; a skip link to `#main`. Home contains the headline, both
  button labels and the Sponsors link; notes pages have the expected previous/next links, each
  note once.
- [x] Run on the current site. Expected: FAIL (no metadata, no headline).

### Task 2: Shell, home and project pages

**Files:** Modify `layouts/index.html`, `layouts/_default/single.html`, `layouts/partials/{head,foot,maturity}.html`,
`content/_index.md`, `content/projects/*.md`. Create `layouts/partials/{icon,waveform,card}.html`,
`layouts/projects/{list,single}.html`, `static/img/` (logo WebP, screenshot cropped to the JamCapture
pane, `og.jpg` 1200x630, `favicon.svg`).

**Interfaces:** project front matter: `use` (record|play|practise), `icon`, `tagline`, `audience`,
optional `logo`, `screenshot`, `screenshot_alt`, `video`. `icon.html` takes an icon name.

- [x] Home order: hero, Record (JamCapture), Play (Stompbox, linux-mao, midi2osc), Practise
  (grillepain, ireal2jjazzlab, then four notes tiles linking to `/notes/#harmony` etc.).
- [x] Project pages: tagline, maturity, audience, picture, body with quick start, repository button.
  `video` renders a "Watch the demo" link only when set. Commands come from each README as published
  on `main`.
- [x] Run the checker. Expected: only the notes checks fail.

### Task 3: Notes pages

**Files:** Modify `layouts/partials/title.html`, `layouts/_default/list.html`. Create
`layouts/notes/single.html`.

- [x] Title of a note without front matter: its first `# ` heading, else the file name.
- [x] Previous/next: ordered unique `.md` links of the `/notes` page that resolve to a page.
- [x] Run the checker. Expected: PASS.

### Task 4: Stylesheet and visual check

**Files:** Move `static/style.css` to `assets/style.css` (fingerprinted, so old cached styles are never mixed with new pages) and rewrite it.

- [x] Palette from JamCapture: background `#12141c`, text `#efe6d2`, muted `#a59a85`, amber
  `#d9ac52`, record red for accents only. Serif headings, system sans body, 70ch notes column.
- [x] Screenshots of home, a project, notes index and a note at 1200 px and 360 px, dark and light;
  measure that page width never exceeds the viewport; compute text contrast.
- [x] Checker and `hugo --minify` pass; whole-branch review; fix findings; commit.
