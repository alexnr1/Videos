# SPIN: two wheels, one story (main accounts)

The format the user picked on 22 Dec 2026, from the videos they like and their own 61.7K hit (Pennywise vs El Silbón).

1. **0-10 s:** blue wheel "WHO SAVES YOU?" stops, full-body reveal; red wheel "WHAT HUNTS YOU?" stops, reveal; VS card.
2. **Story, second person:** you wake up somewhere, one half-burnt rule, the hunter arrives, the saviour crashes in, a big fight.
3. **Twist** that grows out of the rule, then a last line that sours the win and cuts straight back into the wheel.
4. HUD in every story shot: survival chance (goes up and down with the story) and a clock.

Only folklore or public-domain monsters, own art, never another creator's characters or story.

## Files
- `wheel.js`: `wheel(t, {y, side, strip, stop, t0, t1, clip, dim})`, `neon()` titles, `cardOf()`; `WP.KEY = [name, stars, draw]` adds a rig portrait next to the bust cards.
- `ep1-krampus-yule-cat/`: `story.js` (shots), `sched.js` (score; `spin()` puts one tick on every card that passes the pointer), `cues.json`, `sfx.json`, `assets/`. It borrows the rigs from `../krampus-vs-yule-cat/`.
- Build with the shared engine (`series/midnight-breach/engine/README.md`). `assets/vo/words.json` holds the exact API word times: do not run `words.py` over it.
- `rays()` needs a full `#rrggbb` colour.

## New episode
Copy the ep folder, change the two strips (`S1`, `S2`) and stops, write the new story. Keep the script, place and twist different every time.
