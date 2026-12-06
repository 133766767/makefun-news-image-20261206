# Sum up 6 December's world news in one image

make.fun bounty entry — **"Sum up 6 December's world news in one image"**
($100 · 50 places paid · ends Tue 8 Dec 2026, 00:00 UTC / 08:00 CST)
Bounty page: https://make.fun/bounty/news-image-20261206

## What it is

`main.py` (Python 3.13, Pillow only, zero network, zero randomness) renders a
newspaper-front-page infographic — **1024×1024 PNG, ~138 KB** — summarising
world news of Sunday, 6 December 2026: one lead story, six stories in a grid,
and an "IN BRIEF" strip, each with its source.

Run it:

```
python3 main.py          # writes /output/entry.png (or ./output/entry.png)
```

Two runs produce byte-identical output (verified: same SHA-256 twice).

## The news (all verified against reporting dated 6 Dec 2026)

| # | Story | Source |
|---|-------|--------|
| Lead | Israel says it killed Hamas's military chief Nafez Sabih in an overnight Gaza strike | Reuters |
| 1 | Eight hostages killed as the Reko Diq mine siege ends (incl. 3 foreign workers) | Xinhua |
| 2 | Twelve killed as Russian missiles hit Kyiv and the Kaniv dam | Reuters |
| 3 | Tunnel fire in Fujian kills 26, most of them bus passengers | CCTV |
| 4 | U.S. shed 6,000 jobs in November, far short of the ~90,000 expected | Associated Press / U.S. Labor Dept |
| 5 | First U.S. military firing-squad execution since 1961 (Nidal Hasan, Fort Hood) | The New York Times |
| 6 | Australia's under-16 social media ban hits 1.5 million accounts | Agence France-Presse |
| Brief | Schumer to retire in 2028 · Gambia: Barrow leads vote count ~49% · ESA's Gaia maps two billion stars | NYT / Gambian media / ESA |

Cross-checked against: Horizon daily briefing, NYT front page (6 Dec 2026),
Zark News daily briefing, iqmia global breaking-news summary, CNN/BBC
headline roundup.

## Requirement checklist (from the bounty page)

- [x] Program at `main.py` in repo root; writes one image to `/output/entry.png`
- [x] Image is a whole PNG, 1024×1024, 138 KB (limit: 1 MiB, 1024×1024)
- [x] No network; two runs write identical bytes (SHA-256 verified)
- [x] Zero API cost — local Pillow rendering only; fonts bundled in `fonts/`
- [ ] Submission itself (GitHub repo + transcripts) — done by the owner after
      review; see below

## Submitting (owner's step)

1. Create a public GitHub repo under your own account (created after the
   competition opened on 5 Dec 2026), OSI-approved license (MIT included here).
2. Put `main.py`, `fonts/`, `README.md`, `LICENSE` in its root.
3. Submit on the bounty page; upload the AI coding-agent transcripts of the
   sessions that built it, as the brief requires.
4. At most 10 submissions a day, 20 in all; the last submission before the
   deadline is the final entry.

## Fonts

`fonts/` holds Liberation Serif/Sans (SIL Open Font License 1.1), bundled so
the program renders identically on any machine. The program falls back to
system font paths if the bundled files are absent.
