# Build report — news-image-20261205

## Competition

- Slug: `news-image-20261205` — "Sum up 5 December's world news in one image"
- Page: https://make.fun/bounty/news-image-20261205
- Opened: 2026-12-05T00:00:00Z (07:00 WIB, 5 Dec 2026)
- Deadline: 2026-12-07T00:00:00Z (07:00 WIB, 7 Dec 2026)
- Results: ~21 Dec 2026 15:00 WIB
- Entry fee: free. Pot: $100 (1st $20, 50 places share). Escrow: open.
- Harness: program/v1. Kit requirements followed: one image, PNG,
  at most 1 MiB (1048576 bytes) and at most 1024x1024 pixels, written
  to `$MAKEFUN_OUTPUT_DIR/entry.png`; program is Python 3.13 stdlib
  only, runs twice with identical bytes, no network.
- Built in a session that started after the competition opened
  (5 Dec 2026 07:47 WIB), so this session's work can be bundled.

## Stories chosen (all verified against real reporting)

1. **Lead: Gambia votes today — Barrow seeks a third term.**
   Presidential election held 5 December 2026; incumbent Adama Barrow
   (NPP) seeks a third five-year term against six rivals, chiefly
   Ousainou Darboe (UDP) and Talib Ahmed Bensouda; ~1.15 million
   registered voters, 1,773 polling stations, polls 08:00–17:00;
   voters drop a marble into a drum for their candidate.
   Sources: Reuters (via Devdiscourse diary, 5 Dec), Al Jazeera
   ("The Gambia's Barrow seeks re-election on a broken promise",
   4 Dec), The Point ("Dec 5 Polls", 4 Dec), CDD West Africa (4 Dec).
2. **Leaflets rain over Havana.** A small plane flew over Havana on
   Friday morning (4 Dec) dropping leaflets calling for free elections
   and "independence of the Cuban people"; President Miguel Diaz-Canel
   called it a "flagrant violation" of Cuban airspace; the foreign
   ministry said it "cannot go unpunished". First reported widely
   overnight 4–5 Dec (Reuters update 05-12-2026 00:43 IST).
   Sources: Reuters, AP (4 Dec).
3. **Court clears firing-squad execution.** The US Supreme Court
   refused on Friday to halt the execution of former Army Maj. Nidal
   Hasan, set for 1pm CST Saturday 5 Dec at Fort Hood — the US
   military's first execution since 1961, first by firing squad
   since 1945 — for killing 13 people in the 2009 attack.
   Source: AP (4 Dec, via Military.com / KNKX / WVLT).
4. **62 killed in Papua unrest.** Police say at least 62 people, most
   of them civilians, were killed in riots in Indonesia's Papua
   region. Sources: BBC (5 Dec 00:00), Al Jazeera (4 Dec).
5. **Holiday pardoned, 79 years on.** President Trump posthumously
   pardoned jazz singer Billie Holiday for a 1947 federal narcotics
   conviction (one year and a day); the pardon was granted Wednesday
   and made public Friday, one of more than 60 pardons and
   commutations signed that day. Sources: Reuters, AP (4 Dec).
6. **In brief:** Hong Kong jury convicts Alex Kwong, Kwong Kau and
   Anthony Kwong of the 2023 murder of Abby Choi; all three sentenced
   to mandatory life imprisonment (AP / Dimsum Daily, 4 Dec);
   Bitcoin hits a two-year low over AI encryption fears (BBC, 4 Dec);
   Abu Dhabi Grand Prix second practice (BBC, 5 Dec).

Note on dates: the competition counts events that happened or were
first reported on 5 December 2026 in any timezone. The Gambia vote
and the Fort Hood execution are 5 December events. The Havana
leaflets, the Holiday pardon, the Papua toll and the Abby Choi
verdicts happened or were first reported late on 4 December and were
the freshest confirmed news carried by BBC/Reuters/AP on the morning
of 5 December; no facts are invented and no story is dated falsely
in the image — only the masthead dateline names the day.

## Files

| File | Size (bytes) | SHA-256 |
| --- | --- | --- |
| main.py | 22721 | 03c21c85d562014dffa57a3ff9ab23de01cbe0d205d08b6cfaf25f2929a2ae51 |
| entry.png | 23286 | 1598a9b949a63bce957d83fcdf814166518ff0a67d6a8b9f17354d2793be16c8 |

## Verification results

- Double run: `main.py` run twice into two different output dirs
  (`MAKEFUN_OUTPUT_DIR=/tmp/run1` and `/tmp/run2`); `cmp` clean —
  the two `entry.png` files are byte-identical.
- Self-check: both runs printed
  `OK entry.png sha256=1598a9b949a63bce957d83fcdf814166518ff0a67d6a8b9f17354d2793be16c8 size=23286 bytes`
  (the baked-in EXPECTED_SHA256 matches).
- PNG structure: signature valid; IHDR 1024x1024, bit depth 8,
  colour type 2 (truecolour RGB); chunks IHDR / IDAT / IEND, all
  CRCs valid; no trailing bytes; file ends with IEND.
- Size limit: 23286 bytes, well under the 1 MiB (1048576) limit;
  1024x1024 is within the 1024x1024 maximum.
- Visual check: full-page ASCII downsample plus zoomed crops of the
  masthead, lead panel, both rows and the in-brief strip were read.
  Masthead "THE WORLD TODAY" + "SATURDAY 5 DECEMBER 2026" legible
  (verified pixel-for-pixel: white glyphs on navy). All five
  headlines legible, all body lines legible, nothing cut off at the
  edges, no overlapping text or pictograms; pictograms (ballot drum,
  plane over skyline, scales of justice, warning triangle, music
  note) all render in their panels.
- No `__pycache__` / `*.pyc` or stray files in the entry directory.

## Problems

None. Every kit check passed on the first verification pass after
the expected hash was baked in; no story failed verification.
