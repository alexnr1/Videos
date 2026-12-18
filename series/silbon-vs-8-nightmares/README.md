# El Silbón vs 8 Nightmares (kid "you" format)

First episode with our recurring kid ("you"): `series/midnight-breach/characters/kid.py`
(mustard moon hoodie, plaid pyjama bottoms, odd socks, expressive face: brows, pupils, lids, 6 mouths, sweat; IK arms).

Work folder: `work/sbkid` (layers symlinked to work/silbon2d/layers).
- `python3 test.py bg` then `node ras.js bg_cane:2 fg_cane:1 bg_clear:2 dawn:1`: sets (sugarcane corridor, mill clearing, dawn)
- `bash build.sh`: assembles ep.js (engine_top + story + engine_bot) and ep.html
- `opener/`: the two-reel intro (saviour reel lands on El Silbón, nightmare reel → "ALL 8 OF THEM")
- `mix.sh`: narration (6 ElevenLabs clips) over the opener + story sound beds

Note: the pose function is `pose()`; the old name `hum()` clashed with a sound helper and silently froze every slasher pose.
