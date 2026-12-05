# Build notes — news-image-20261204 (acct031)

## Image

- `entry.png` (1024×1024, 977,355 bytes, sha256
  `8324488eb27f3e6a372b081677844904b4100dc2f6af9273145dc07b7d0f1e16`)
  is the acct031 seeded variant of the v2 render: same 42-story
  newspaper layout for Friday 4 December 2026 (navy header, numbers
  strip, UTC timeline, 15 drawn heroes, 27 in-brief stories, numbered
  world map with real Natural Earth coastlines), with the 15 hero
  illustrations drawn from seed 31 — layout, text, numbers and map
  identical to the user-approved reference; only the illustrations
  differ per account.
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin; the map uses real coastlines, not hand-drawn shapes.
- `main.py` is a fresh copy-entrypoint written for this account: it
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback: a temp folder
  outside the repo), verifies the copy byte-for-byte with SHA-256, and
  exits 0. Stdlib only; it never writes inside the repo.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Excluded on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  first time since August 2024; evening flush to ~$42,000; close
  ~$45,358, down ~14%.
- Each hero is tagged CONFIRMED, OFFICIAL or REPORTED.

## Checks

- Validator on the render: 0 text-box overlaps, 0 tile-bounds
  violations; full image and map zooms read.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  is empty); only glyph data embedded in code is allowed.
