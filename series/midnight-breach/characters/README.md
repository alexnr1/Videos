# Character roster (Midnight Breach)

Every character, human or monster, is drawn in the house style of Spring-heeled Jack in `../gen.py` (preview.png):
crisp angular jawlines and silhouettes, moody desaturated colours, deep shadows, dramatic rim light.
No goofy cartoon faces, no bright clip-art colours. Build with `lib.blade()` / `lib.poly()` (straight-edged,
angular shapes), gradients from `lib.EXTRA`, and a rim filter (`rimWarmSoft`, `rimWarmBR`, `rimCoolR`, `rimCoolT`).

| Module | Character | Functions | First episode |
|---|---|---|---|
| `jack.py` | Spring-heeled Jack, Cell 13 (London 1837) | `head()`, `rig()`, `dive()`, `eyes()` (cell bust: `../gen.py`) | Ep 1 |
| `constable.py` | The Constable, a London "Peeler", 1837 | `constable()`, `rig()`, `lantern()` | Ep 1 |
| `black_shuck.py` | Black Shuck, demon hound of East Anglia (Bungay and Blythburgh, 1577) | `shuck()`, `rig()` | Ep 2 |

Add one module per new character (monsters, historical figures, guards, survivors, legends) so any two can
share a scene later. Each draws in local coordinates and takes `(d, x, y, s)`.

Every module has `rig(d, x, y, s, ..., P)`: it wraps each moving part in `<g id="{P}_{part}" data-px data-py>`
(pivot in local coordinates) so a page can pose it per frame. Parts:
- Jack: body, wingL/wingR, armL/armR, clawL/clawR, legL/legR, head, eyes, jaw, fire, lid.
- Constable: body, skirt, armT/armT2 (truncheon), armL (lantern arm), lantern, lglow, head, mouth, lid.
- Black Shuck: body, legFF/legFN/legBF/legBN, tail, head, jaw (negative rotation opens), smoke, eyes, lid.
`lid` and `mouth` start at scaleY 0.001 (open eye / closed mouth); scaleY 1 closes the eye or opens the shout.
- `plains_cast.py`: El Silbón, Jason, Freddy, Myers, Ghostface, Pennywise, Slender Man, Chucky, Leatherface, farm dog (El Silbón vs 9 Saviours)
- `thirteenth.js` (canvas): **The Thirteenth**, our own monster. 2.8 m of black basalt under a carved ivory veil; a gold-lit crack opens on one amber eye (`crack` 0..1,
  `look`), two endless arms (`L`/`R` targets), two small folded ones, brass number tags at its waist, `back` view. *The Thirteenth.*
- `statues.js` (canvas): `figure(o)` poses any stone person from joints; `statue(1..11)` are the museum's visitors (4 wears the ticking watch).
- `mari.js` (canvas): **Mari Lwyd**, 2.5 m horse skull, sheet, ribbons, holly and bells. `mari(t, o)` front, `mariSide(t, o)` faces left, `skullF`/`skullS` heads only;
  `jaw`, `eye`, `head`, `hx`/`hy`, `lean`, `sway`, `look`. *Mari Lwyd.*
- `kid.py` is the old front-only SVG kid. New episodes use the canvas kid in `../engine/kid.js` (any angle, walks away from camera, hands in front).
