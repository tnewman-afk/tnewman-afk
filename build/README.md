# How the profile is drawn

`generate.py` reads contributions, stars and the latest DashDeck release from GitHub and draws the five
pictures in `assets/`. It needs Python 3 and nothing else. The *Refresh profile* workflow runs it every six
hours and commits only when something changed.

| File | Picture |
|---|---|
| `city.py` | Midnight: one building per day, one floor per contribution |
| `drive.py` | DashDeck: one gold star in the sky per GitHub star. From 100 stars the count is written too (`SAY_FROM`) |
| `sunrise.py` | Flipper Renewed: one pixel star per GitHub star, up to five |
| `daylight.py` | OneConnect |
| `dusk.py` | Cairn |
| `kit.py` | Shared drawing helpers |
| `art.json` | Letterforms, wordmarks and the dolphin's frames, as plain outlines |

Letterforms are from [Barlow](https://github.com/jpt/barlow), copyright 2017 The Barlow Project Authors,
under the [SIL Open Font License 1.1](https://openfontlicense.org).
