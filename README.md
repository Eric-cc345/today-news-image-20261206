# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Eric-cc345/today-news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Eric-cc345/today-news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Local entry prepared for the make.fun bounty
"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"
(https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1,
$5, 10 places paid, ends 2026-12-06 23:35 Asia/Shanghai / 2026-12-06 15:35 UTC).
Slug, prize and deadline confirmed from the official make.fun bounty page
and the downloaded kit (`competition.yaml`: `reward_usd: 5`,
`opens_at: 2026-12-05T17:46:48Z`, `deadline: 2026-12-06T15:35:00Z`,
no `entry_fee` field anywhere; the bounty page lists no entry fee).
**Not submitted.** Prepared locally for the owner's confirmation first.

## Design

A broadsheet-style front page, 1024×1024 PNG: masthead with date,
three lead panels (five oil tankers ablaze in the Strait of Hormuz;
Fort Hood shooter Nidal Hasan executed by firing squad; Saudi-led
coalition downs a missile bound for Riyadh), fifteen region-coloured
story cards (18 stories total), a "day in numbers" strip and a source
line. Every story is reporting dated Sunday 6 December 2026; events
from 5 December (the F-16 downing, the tunnel fire, the Waltz
appointment) were deliberately left out so the page covers only
6 December.

## Files

- `main.py` — entry program (Python 3, standard library only).
  Copies bundled `entry.png` to `/output/entry.png`
  (locally, if `/output` does not exist, to `./output/entry.png`).
  No network, no randomness: repeated runs write identical bytes.
- `entry.png` — 1024×1024 image, 179,450 bytes, under the 1 MiB limit.
- `make_image.py` — authoring script (Pillow + DejaVu fonts;
  not needed to run the entry).
- `LICENSE` — MIT (OSI-approved).

## Run and verify

```sh
python3 main.py && sha256sum output/entry.png
python3 main.py && sha256sum output/entry.png   # identical
python3 -c "from PIL import Image; im=Image.open('output/entry.png'); print(im.size, im.format)"
ls -l output/entry.png                            # <= 1048576 bytes
```

Verified 2026-12-06 ~09:20 Asia/Shanghai: 1024×1024 PNG, 179,450 bytes,
two runs byte-identical, SHA-256
`18c68f7df8cca469509edcb0ae5b33c70dc978d9abfb81e539273d9f19b8cf79`.
Render-checked visually: all three lead titles fit, all lead bodies
end in complete sentences, all 15 cards complete, no overflow.

## Sources (checked 2026-12-06, reporting dated 6 December 2026)

Stories were checked against the 6 December 2026 world-news pages of
these outlets (AP / AFP / Reuters wires and UN News). Only the section
URLs actually opened are listed; no per-article URL is invented.

- The Manila Times, World (AP/AFP/Reuters):
  https://www.manilatimes.net/world
- Lokmat Times, International:
  https://www.lokmattimes.com/international/?utm_source=www.lokmattimes.com&utm_medium=hamburger-menu
- SimpleLife.news, Daily News December 6, 2026:
  https://simplelife.news/regions/jp/en/latest.html
- The Daily Jagran, school-assembly headlines December 6, 2026:
  https://www.thedailyjagran.com/education/news/todays-school-assembly-news-headline-december-6-2026-check-top-national-international-and-sports-news-here-10338793

## Before any submission (not done here)

- Owner confirmation.
- A public GitHub repository owned by the owner's account (created
  after the competition opened, 2026-12-05 17:46:48 UTC), or a source
  bundle, containing `main.py` + `entry.png` + `LICENSE`; README must
  carry the competition's three live make.fun badges and GitHub About
  must have a make.fun website + `makefun` topic (kit RULES.txt).
- The AI coding-agent transcripts of the sessions that built it,
  uploaded with the submission (not fabricated; to be supplied from
  the real session records at submission time). Transcript bundle
  requires make.fun API-key login, which is blocked from this machine
  (POST timeouts); wallet binding/signature and the submit click are
  owner-side, as for the other 10 prepared entries.
