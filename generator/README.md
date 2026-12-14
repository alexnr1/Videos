# LIGHTS OUT FILES generator

Code-drawn horror shorts: Python writes SVG, local Chromium (Playwright) renders it, numpy synthesizes music
and SFX, ElevenLabs Adam narrates, ffmpeg encodes. Rules for every episode live in the repo's `CLAUDE.md`.

```
generator/
  characters/        the monster vault (46 characters) + shared drawing helpers
    vault.py         registry, hallway picker, history of which episode showed whom
    history.json     cells each past episode used (keeps hallways fresh)
    legends3.py      newest 14 (Rake, Chupacabra, Black Shuck, Baba Yaga, ... Haunted Furby)
    lineup2.py       ink helpers: P (outlined path), F (fill), L (line), tlimb (tapered limb), DEFS
    sheet.py         contact sheet of the vault -> vault_sheet.svg / vault_sheet.jpg
  fonts/             Anton, Caveat, Special Elite, UnifrakturMaguntia (SIL OFL, see OFL.txt)
  assets/            film grain + dust frames, copied into each episode's art/ by build.py
  episodes/ep03_krampus/   a complete breach episode (see its README); copy it to start a new one
```

## Vault

```bash
cd generator/characters
python3 vault.py list                              # all characters, kind, tag, debut episode
python3 vault.py pick ep04 --breach rake           # preview the ep04 hallway
python3 vault.py pick ep04 --breach rake --record  # lock it in (writes history.json)
python3 sheet.py && node render_svg.cjs vault_sheet.svg vault.png   # look at everything
```

Each character is a function drawing one creature centred on `cx=540`, feet on `y=1500`, using the helpers
in `lineup2.py`; glowing eyes get `class="eye"` so the page can pulse them. To add one: write the function
(in `legends3.py` or a new `legends4.py`), register it in `VAULT` in `vault.py`, check it on the sheet.

In an episode's hallway, build the cells from `vault.pick_lineup(episode, breach)` instead of a fixed list;
it returns 16 cells (seeded per episode) with 2-3 never-shown creatures and the breached monster's empty cell.
