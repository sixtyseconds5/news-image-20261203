# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/sixtyseconds5/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/sixtyseconds5/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up 3 December 2026's world news
in a single picture — the entry for the make.fun competition
**news-image-20261203**, "Sum up 3 December's world news in one image".

![The World in One Day — Thursday 3 December 2026](entry.png)

## How to run

Generate the poster from scratch (needs Pillow):

```bash
pip install pillow
python3 gen_poster.py   # draws entry.png, 1024 x 1024
```

Publish the finished poster where the make.fun harness expects it
(standard library only, byte-identical copy every run):

```bash
python3 main.py                              # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py  # or any directory you choose
```

## The stories covered

All stories were verified against BBC, Reuters, AP and wire reports of
3 December 2026.

- **Lead — Kyiv, Ukraine.** Russian strikes kill 25 across Ukraine; German
  embassy hit. Drones hit central Kyiv, killing 10 in the capital and
  shattering windows at the German embassy; a strike on a Kharkiv bus
  station killed six more, and over 90 people were injured.
- **Beijing.** Kim Jong Un ends his first state visit to China in 44 years.
  Xi Jinping vowed China's "firm support" as Kim — in Beijing since Tuesday
  aboard his armoured train — heads home on Thursday.
- **Mauritania.** 224 dead as a migrant boat capsizes off Nouadhibou. Of
  395 people aboard the boat from Bargny, Senegal, bound for Spain's Canary
  Islands, 171 survived.
- **Lebanon.** A UN report finds Israel may have committed crimes against
  humanity in Lebanon, and that Hezbollah attacks on Israel were also war
  crimes.
- **Myanmar.** A school bus plunges into a ravine near Mandalay; 24 killed,
  among them ten students, three teachers and nine kitchen staff.
- **Washington.** Nvidia chief Jensen Huang faces the Senate over how Nvidia
  AI chips reached China, after a 12-hour closed-door grilling.
- **India.** Modi's parliament-expansion bills clear their first hurdle: the
  Lok Sabha passed the Delimitation Bill by 363 votes to 166.
- **Also today.** Trump clears Syria for US military assistance; South
  Africa beat Bangladesh by six wickets in the first ODI; the EU boarded a
  suspected Russian shadow-fleet ship; the dollar hit a 19-month high.

## Notes

- Every illustration on the page is drawn from shapes in code
  (`gen_poster.py`) — no photographs, no downloaded assets, no network.
- `main.py` uses only the Python standard library and copies `entry.png`
  byte for byte, so running it twice produces identical output.
