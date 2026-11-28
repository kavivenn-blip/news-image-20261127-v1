# RESEARCH — news-image-20261127-v1

## What this is

A single 1024×1024 newspaper-style image summing up world news from **Friday
27 November 2026**. Press time printed on the image: **23:30 UTC, 27 Nov 2026**.
Concept: **"NO DEAL FRIDAY"** — the verdict line is *"No deal in Brussels. No
passage in the Gulf. No majority in Wellington."*

Structure: masthead (the date is the largest text on the page) → region bar
(40 stories · 7 regions) → dark numbers strip (6 numbers of the day) → UTC
timeline (7 time-stamped events) → 3 lead cards → numbered-pin world map →
12 feature cards → numbered list 16–40 → DATE CHECK box → footer. Card
numbers, map pin numbers and list numbers are the same, in order of
importance. Regions: Europe 12, Americas 10, Asia-Pacific 5, Middle East 5,
Africa 4, Oceania 2, World 2 — 40 stories in total, matching the count
printed on the image.

## How the image was made

The page was drawn fresh in the build session that produced this repository:
an original HTML layout with inline SVG scenes (EU summit table, drone
flight path, Wellington parliament, schematic world map), rendered once with
headless Chromium to `entry.png`. No photographs, no AI-generated images, no
network at render time or at runtime. `main.py` (Python 3.13, standard
library only) only copies the bundled `entry.png` to `/output/entry.png`, so
every run writes identical bytes.

## Fonts

- **Gelasio** (headlines, numbers) and **Source Sans 3** (body, labels),
  both under the SIL Open Font License 1.1. The `.woff2` files in `fonts/`
  are the OFL-licensed fonts, redistributed under that licence.

## Verification done in the build session

- `entry.png`: 1024×1024 px, PNG, RGB, **253,626 bytes** (limit 1,048,576).
  SHA-256: `fe803261d7bf237797507aeab0e4e42b9a42d2b04893b60b69693757be83d7ff`.
  (Putaran 2: cerita 21 diganti — Prancis resesi −0,2%, INSEE 27 Nov 2026 —
  menggantikan paket F-16 $621,9jt yang ternyata persetujuan 25 Nov.)
- `main.py` run twice into two directories: both outputs byte-identical to
  each other and to `entry.png` (same SHA-256 above).
- Main-text sizes measured in the rendered page: masthead date 58 px,
  numbers-strip values 38 px, lead headlines and lead bignums 35 px, feature
  bignums 35 px — each ≥ 10 px when the image is viewed 300 px across.
- Contrast of every text/background pair on the page measured ≥ 4.5:1
  (44 pairs checked, 0 failures). No section or card overflows its box.
- Scaled views at 300 px and 390 px wide inspected: the date, the six
  numbers, the three lead headlines and the feature numbers stay legible.

## Sources — all 40 stories, primary source dated 27 Nov 2026

| # | Story | Primary source, 27 Nov 2026 |
|---|-------|------------------------------|
| 01 | EU summit ends with no deal (2028–34 budget, €45bn Ukraine loan) | AP via France 24 / Euronews |
| 02 | Russia launches 155 drones on Ukraine overnight, 110 downed | Kyiv Post |
| 03 | New Zealand final count: parliament hung 65–65 | AP, Reuters, AAP |
| 04 | Brent $97.30 a barrel, highest since 9 Nov | Reuters, 09:35 GMT |
| 05 | Mecca defence pact sealed (Türkiye–Pakistan–Saudi Arabia) | AP, Reuters |
| 06 | US disables second ship in the Gulf of Oman | AP (CENTCOM) |
| 07 | Trump tells Putin to pull back | Reuters |
| 08 | Famine risk worsens in 16 global hotspots | Reuters (FAO / WFP) |
| 09 | 8 migrants dead off El Hierro, Canary Islands | Reuters |
| 10 | Asia stocks rally (Kospi +4.3%) | The Edge Asia, InvestingLive |
| 11 | 76 hostages freed in Cartagena after 17 hours | BBC, Al Jazeera |
| 12 | Venezuela to lift bans on opposition holding office | BBC |
| 13 | BepiColombo enters wrong Mercury orbit (75h, not 58h) | CNN (ESA) |
| 14 | NASA space-crop system flies to the ISS on Sunday | NASA |
| 15 | Storm soaks US East Coast into Black Friday | AP |
| 16 | Spain votes in snap election on Sunday | AP / CNBC |
| 17 | Sabotage warning: mass-casualty event possible in Europe | The Guardian (IISS) |
| 18 | UNIFIL's last days in Lebanon | AP |
| 19 | Zelenskyy urges US to press Putin | AP |
| 20 | Baghdad: $100bn lost to oil smuggling; Kirkuk oil seized | The National, Shafaq News |
| 21 | France enters technical recession: Q3 GDP -0.2% (revised from -0.1%) | INSEE release 27 Nov 2026; Reuters (PARIS, 27 Nov), Le Monde 27 Nov |
| 22 | 13 Niger National Guard soldiers killed | Africa Center (Niger defence ministry) |
| 23 | Sudan military downs drone in South Kordofan | Sudan military, via live blog |
| 24 | Cargo ship sinks off Cuba, 1 dead | Athena Glaux |
| 25 | Peru votes for president on Sunday | Latin America Advisor |
| 26 | WHO chief in Cuba; UN gives $2m for vaccines | Al Jazeera |
| 27 | Dominique de Villepin, 73, returns to French politics | AP |
| 28 | Russia warns Estonia over border closure | Russia, via live blog |
| 29 | €70m pledged to clear landmines in Ukraine | Live blog, Brussels conference |
| 30 | Seoul returns 6 North Korean defectors | Live blog |
| 31 | Taiwan votes in local elections on Saturday | AJP NOW, ING |
| 32 | Nvidia curbs server shipments to Southeast Asia | Informist Media (Financial Times) |
| 33 | China industrial profits +20.1% y/y in October | InvestingLive |
| 34 | Steelers beat Broncos 27–5 | TSN |
| 35 | Nottingham Forest beat Chelsea 3–2 | Sky Sports |
| 36 | Rocket Lab launches StriX-14 (00:15 UTC) | Space Center Ukraine |
| 37 | ECOWAS gives Gambia $480,000 for December election | PANA |
| 38 | UNHCR warns funding cuts threaten protection work | PANA |
| 39 | OPEC+ meets Sunday on 2027 output | Reuters |
| 40 | US Army deploys first "Dark Eagle" hypersonic battery | AJP NOW |

## Deliberately left out of the main picture

Stories that happened or were first reported on other days are listed in the
image's own DATE CHECK box, not in the 40: Hormuz mine claims (25 Nov),
Jazan refinery hit (26 Nov), Kuwait drone attack (25 Nov), Gaza strikes
(26 Nov), Cairo tanker fire (25 Nov), Ebola passing 12,000 cases (26 Nov),
ECB chief named (26 Nov), Chen Jining probe (24 Nov), UK net migration
77,000 (26 Nov), Canary record arrivals (24 Nov), Congo cobalt ban
(23 Nov), Thanksgiving NFL games (26 Nov), and others. Claims that could
not be verified to a primary source (a Ukrainian laser-drone claim carried
by one aggregator; conflicting Shenzhen index figures) were not used at all.
