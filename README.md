# Front Page: Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/FajarRizikAinulyakin/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/FajarRizikAinulyakin/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One page that sums up the world's news of Saturday 5 December 2026: the
Gambia votes for a president, leaflets rain over Havana, a firing-squad
execution is cleared in Texas, and a jazz legend is pardoned 79 years on.

![Front Page: Saturday 5 December 2026](entry.png)

## The day's news

- **Lead — Gambia votes for its future.** Gambians vote today in a
  presidential election. President Adama Barrow seeks a third term against
  six rivals, including Ousainou Darboe and Talib Ahmed Bensouda. About
  1.15 million people are registered to vote at 1,773 polling stations,
  dropping a marble into a drum for their candidate. (Reuters, Al Jazeera,
  The Point)
- **Havana — Leaflets rain over Havana.** A small plane dropped leaflets
  over the capital demanding free elections. President Miguel Diaz-Canel
  called it a flagrant violation of Cuban airspace. (Reuters, AP)
- **Washington — Court clears firing squad.** The US Supreme Court refused
  to halt the execution of Nidal Hasan, set for 1pm today at Fort Hood —
  the US military's first execution since 1961. (AP)
- **Indonesia — 62 killed in Papua unrest.** Police say at least 62
  people, most of them civilians, were killed in riots in Indonesia's
  Papua region. (BBC, Al Jazeera)
- **Washington — Holiday pardoned, 79 years on.** President Trump
  posthumously pardoned jazz singer Billie Holiday for a 1947 drugs
  conviction — one of more than 60 pardons signed this week.
  (Reuters, AP)
- **In brief:** three men get life in prison for the 2023 murder of Hong
  Kong socialite Abby Choi (AP); Bitcoin hits a two-year low as AI
  encryption fears spread (BBC); Abu Dhabi Grand Prix practice opens the
  Formula 1 season finale.

## The program

`main.py` is a deterministic, standard-library-only Python program. It
draws the whole front page — masthead, headlines, story panels with small
pictograms, in-brief column and sources footer — with a hand-rolled
5x7 bitmap font and a hand-rolled PNG encoder (zlib + struct). No
network, no clock, no randomness, no arguments: every run writes the
same bytes to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), and
the program self-checks its output against a baked-in SHA-256.

## How to run

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## Files

- `main.py` — the program that draws the front page (stdlib only)
- `entry.png` — the 1024x1024 front page it produces
- `README.md` — this file
- `BUILD-REPORT.md` — competition facts, sources and verification results
- `LICENSE` — MIT license
