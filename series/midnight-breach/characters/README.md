# Character roster (Midnight Breach)

Every character, human or monster, is drawn in the house style of Spring-heeled Jack in `../gen.py` (preview.png):
crisp angular jawlines and silhouettes, moody desaturated colours, deep shadows, dramatic rim light.
No goofy cartoon faces, no bright clip-art colours. Build with `lib.blade()` / `lib.poly()` (straight-edged,
angular shapes), gradients from `lib.EXTRA`, and a rim filter (`rimWarmSoft`, `rimWarmBR`, `rimCoolR`, `rimCoolT`).

| Module | Character | Functions | First episode |
|---|---|---|---|
| `jack.py` | Spring-heeled Jack, Cell 13 (London 1837) | `head()`, `dive()`, `eyes()` (cell bust: `../gen.py`) | Ep 1 |
| `constable.py` | The Constable, a London "Peeler", 1837 | `constable()`, `lantern()` | Ep 1 |

Add one module per new character (monsters, historical figures, guards, survivors, legends) so any two can
share a scene later. Each draws in local coordinates and takes `(d, x, y, s)`.
