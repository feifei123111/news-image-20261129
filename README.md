# The World in One Day — Sunday 29 November 2026: 38 dated stories, 11 regions, 16 fields, 12 illustrations, world map, date check

A single-image broadsheet front page summing up the world news of Sunday 29 November 2026: 38 stories, every one first reported that Sunday and checked against wire datelines, across 11 regions and 16 fields, with 12 editorial illustrations drawn for this page, a world map marking 15 story locations, and a date-check panel that names what was verified — and what was deliberately left out.

Running `main.py` places an exact copy of the finished `entry.png` at `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), verifying its SHA-256 so the grader's two runs deliver byte-identical output. `make_page.py` composes the page with Pillow from the illustrations in `assets/` and the map in `assets/map.png`; it writes `entry.png` at 1024x1024, inside the bounty's 1 MiB gate.

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/feifei123111/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/feifei123111/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

## On the page

- **Lead** — Spain swings right: the People's Party (133 seats) and Vox (52) win a majority; Pedro Sánchez concedes after eight years (Guardian, CBS).
- **Illustrated** — two tankers hit mines in the Strait of Hormuz (Middle East Eye, CBS); Russia says 1,246 Ukrainian drones were downed in a night (CBS, Euronews); Taiwan's DPP gains in local elections and the KMT holds Taipei (Guardian, BBC); Pakistan sends troops to defend Saudi Arabia (PBS, BBC); the Kunar school blast toll rises to 10 students; tens of thousands rally in Tbilisi for the EU path; 2,000 migrants reach Crete in a day; Swiss voters ease arms exports and ban loud fireworks; measles deaths hit a historic low, the WHO says; Antonelli wins the Qatar Grand Prix.
- **Map** — 15 numbered places: Madrid, Hormuz, Zaporizhzhia, Jeddah, Taipei, Asadabad, Tbilisi, Crete, Switzerland, Bologna, The Hague, Kohlu, West Kordofan, Melbourne, Gopalganj.
- **Grid and in brief** — Eisenkot ends unity talks with Netanyahu; Israel approves a pilot Gaza stabilisation force; Duterte's ICC trial opens on Monday; Myanmar airstrikes kill 60+; drone attacks kill 14 in West Kordofan; 11 coal miners killed in Balochistan; plus 20 one-line briefs from France's credit outlook to the LA aftershocks.
- **Strips** — Italy beat Spain 2-1 for a fourth straight Davis Cup; S&P 500 +1.6%, Shanghai +3.73%, Brent $90.84.
- **Date check** — every story first reported on Sunday 29 November 2026, checked against wire datelines (Reuters, AP, AFP, BBC, The Guardian, France 24, Al Jazeera). Left out on purpose: the Kunar school blast itself (Sat 28 Nov — only its rising toll is Sunday's news) and the Macy's parade (Thu 26 Nov).

## How it is made

`make_page.py` draws the broadsheet with Pillow: a newspaper nameplate with the day's coverage counts, a lead story, four illustrated stories, a Natural Earth world map with numbered markers beside six small illustrated stories, a three-column text grid, an in-brief list, a sport and markets strip, and the date-check panel. The illustrations were generated for this edition and checked one by one for garbled text before use. `main.py` is the submitted program: standard library only, no network, and it verifies the SHA-256 of its copy so the grader's two runs deliver byte-identical output.
