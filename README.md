# Autonomous Lunar Rover Navigation

**Vision-Based Route Planning, Obstacle Avoidance, and a Buildable Prototype
Platform**

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC
2026 First Edition · Apache License 2.0 · DOI 10.5281/zenodo.24750531

---

## What this book is

The Moon has no GPS, no atmosphere, and no second chance. A rover there must
see the ground ahead, decide what it can cross, and refuse the terrain it
cannot leave — with nobody at the controls.

This book builds that machine from first principles, and ends with a
prototype you can actually build.

It begins with the physics of lunar regolith, which is not sand, and with
the numbers that decide whether a route is possible: the Bekker parameters
of the soil, the slip of a wheel on it, and the energy a traverse actually
costs. It then takes the perception stack from photons to traversability,
the planning stack from cost map to refusal, and the hardware from a
rocker-bogie chassis to a parts list with current prices and datasheets.

**Every rover that has driven on the Moon has been wheeled. This book
explains why, with measurements.**

The platform decision is settled in Chapter 4 on the numbers rather than on
preference: the cost of transport of Opportunity is 1.38 against 3.3 to 6.98
for the legged systems in the same study, and there is no legged lunar rover
in the flight heritage at all. The book then takes the opposite question
seriously — what a legged rover would buy, and in what circumstances the
answer would change.

The crater requirement is treated as the central case rather than an
afterthought. Opportunity's seven-week struggle to climb out of Eagle Crater
in 2004 is the episode the book returns to, because it was not a failure of
mobility: it was a rover that entered a crater it could not leave.

## Contents

```
source/          the LaTeX manuscript
  preamble.tex   identity, design tokens, page furniture
  frontmatter.tex, body.tex, backmatter.tex
  cover_front.tex, cover_back.tex
  chapters/      ch01.tex .. ch24.tex
figures/         cover plates and eight book figures
build/           figure, cover, index and verification scripts
research/        source ledger and the four findings reports
data/            the LROC crater catalogue and the LROC image strip
output/          the finished PDF
```

## Building

```sh
./build.sh
```

Requires XeLaTeX, `makeindex`, Python 3 with matplotlib and Pillow, and the
fonts in `fonts/` (Outfit). The script copies the fonts into `~/.fonts`,
regenerates the figures, counts the words, runs XeLaTeX, runs `makeindex`,
then re-runs XeLaTeX to inject the final page and word counts into the
colophon.

Regenerating the artwork:

```sh
python3 build/make_figures.py     # four charts from the crater catalogue
python3 build/make_diagrams.py    # four schematic diagrams
./build/make_covers.sh            # front and back covers
```

One generator owns each figure: the four computed charts come from
`make_figures.py` and the four schematics from `make_diagrams.py`, so
neither can overwrite the other's work.

The cover artwork was generated as an original lithographic plate and is not
reproducible from the scripts. `build/make_cover_art.py` crops it, bakes in
the legibility scrim and writes the 300 DPI plates; `source/cover_front.tex`
and `source/cover_back.tex` set the typography over them, so the cover type
is vector and uses the book's own fonts.

## Verification

```sh
python3 build/verify.py
```

Seventeen gates, each one a hard requirement: 6 x 9 trim, no Type 3 fonts,
all fonts embedded, bookmarks and metadata present, no undefined references,
no missing glyphs, balanced environments in every chapter, no raw LaTeX
markers in the extracted text, all 24 chapters present, a populated index,
and the figures both present and referenced. The script exits non-zero if
any gate fails.

## The research materials

`research/` is the evidentiary record behind the book, and it is meant to be
read alongside it.

| File | What it holds |
|---|---|
| `source_ledger.md` | Every source relied on, with what each one supports |
| `rover_navigation_findings.md` | The planning stack: 69 primary sources |
| `lunar_vision_perception_findings.md` | Perception and datasets: 10-part report |
| `hw_findings.md` | Platform specifications and the wheeled-vs-legged comparison |
| `data_findings.md` | Terrain data, simulators and regolith simulants |
| `rover_electronics_findings.md` | Per-part specs, prices and datasheets |
| `cover_draw.json` | The recorded random draw of the cover style |

## Licence

Published under the Apache License, Version 2.0. The complete licence text is
in `LICENSE` and at <https://www.apache.org/licenses/LICENSE-2.0>.

© 2026 Gerald Enrique Nelson Mc Kenzie, Tico Internet LLC.
DOI 10.5281/zenodo.24750531.
