#!/usr/bin/env python3
"""LIGHTS OUT FILES character vault.

Every entry draws one creature centred on cx=540 with its feet on y=1500 (the hallway cell frame).
`pick_lineup()` builds a breach-episode hallway: 16 cells shuffled from the vault, seeded per episode,
with 2-3 creatures that no earlier episode has shown, and the breached monster's empty cell.

    python3 vault.py list                       # every character, with debut episode
    python3 vault.py pick ep04 --breach rake    # preview an ep04 hallway (doesn't record it)
    python3 vault.py pick ep04 --breach rake --record   # pick and record it in history.json
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lineup2 as LU, monsters as M, legends as G, legends2 as G2, legends3 as G3, jack as J

def _shift(fn, dx):
    return lambda: f'<g transform="translate({dx},0)">{fn()}</g>'

def _jack():
    return f'<g transform="translate(540,1500) scale(.8) translate(-540,-1500)">{J.jack_stand()}</g>'

# id: (NAME PLATE, draw, TAG, kind)   kind: folklore | cryptid | scp | ghost | internet | meme
VAULT = {
    # --- folklore & legends
    "krampus":        ("KRAMPUS", G2.krampus, "ALPINE FOLKLORE", "folklore"),
    "spring_heeled":  ("SPRING-HEELED JACK", _jack, "LONDON, 1837", "folklore"),
    "wendigo":        ("THE WENDIGO", G2.wendigo, "ALGONQUIAN LEGEND", "folklore"),
    "skinwalker":     ("THE SKINWALKER", G2.skinwalker, "DESERT FOLKLORE", "folklore"),
    "banshee":        ("THE BANSHEE", M.banshee, "IRISH FOLKLORE", "folklore"),
    "kuchisake":      ("KUCHISAKE-ONNA", G.kuchisake, "AM I PRETTY?", "folklore"),
    "llorona":        ("LA LLORONA", G.llorona, "THE WEEPING WOMAN", "folklore"),
    "bloody_mary":    ("BLOODY MARY", G2.bloody_mary, "MIRROR ENTITY", "folklore"),
    "siren":          ("THE SIREN", G2.siren, "IT CALLS AT NIGHT", "folklore"),
    "baba_yaga":      ("BABA YAGA", G3.baba_yaga, "SLAVIC FOLKLORE", "folklore"),
    "black_shuck":    ("BLACK SHUCK", G3.black_shuck, "EAST ANGLIA", "folklore"),
    "headless":       ("HEADLESS HORSEMAN", G3.headless_horseman, "SLEEPY HOLLOW", "folklore"),
    "dullahan":       ("THE DULLAHAN", G3.dullahan, "IRISH FOLKLORE", "folklore"),
    "kelpie":         ("THE KELPIE", G3.kelpie, "SCOTTISH LOCHS", "folklore"),
    "bunyip":         ("THE BUNYIP", G3.bunyip, "AUSTRALIAN SWAMPS", "folklore"),
    "nuckelavee":     ("NUCKELAVEE", G3.nuckelavee, "ORKNEY ISLANDS", "folklore"),
    # --- cryptids
    "mothman":        ("MOTHMAN", M.mothman, "POINT PLEASANT", "cryptid"),
    "jersey_devil":   ("JERSEY DEVIL", G.jersey_devil, "PINE BARRENS", "cryptid"),
    "chupacabra":     ("CHUPACABRA", G3.chupacabra, "PUERTO RICO, 1995", "cryptid"),
    "flatwoods":      ("FLATWOODS MONSTER", G3.flatwoods, "WEST VIRGINIA, 1952", "cryptid"),
    "hopkinsville":   ("HOPKINSVILLE GOBLIN", G3.hopkinsville, "THEY FLOAT", "cryptid"),
    "crawler":        ("THE CRAWLER", G2.crawler, "SUBTERRANEAN", "cryptid"),
    # --- historical ghosts & hauntings
    "plague_doctor":  ("THE PLAGUE DOCTOR", G2.plague, "EST. 1619", "ghost"),
    "robert":         ("ROBERT", G.robert, "KEY WEST, 1904", "ghost"),
    "bell_witch":     ("THE BELL WITCH", G3.bell_witch, "TENNESSEE, 1817", "ghost"),
    "doll":           ("THE DOLL", M.doll, "CASE 031", "ghost"),
    "hollow":         ("THE HOLLOW", LU.hollow, "CASE 117", "ghost"),
    "mother":         ("THE MOTHER", _shift(LU.mother, -350), "CASE 009", "ghost"),
    "warden":         ("THE WARDEN", _shift(LU.warden, 350), "CASE 004", "ghost"),
    # --- SCPs
    "scp173":         ("SCP-173", G.scp173, "THE SCULPTURE", "scp"),
    "scp096":         ("SCP-096", G2.scp096, "THE SHY GUY", "scp"),
    # --- internet horror
    "static_man":     ("THE STATIC MAN", G2.static_man, "SIGNAL LOST", "internet"),
    "rake":           ("THE RAKE", G3.rake, "IT WATCHES YOU SLEEP", "internet"),
    "hat_man":        ("THE HAT MAN", M.hat_man, "SLEEP PARALYSIS", "internet"),
    "smile":          ("THE SMILE ENTITY", G2.smile, "IT SEES YOU", "internet"),
    "bacteria":       ("THE BACTERIA", G2.bacteria, "THE BACKROOMS", "internet"),
    "alternate":      ("THE ALTERNATE", G2.alternate, "DO NOT LET IN", "internet"),
    "bek":            ("BLACK-EYED KIDS", G.bek, "DON'T LET THEM IN", "internet"),
    "grin_tv":        ("THE GRIN TV", M.grin_tv, "DO NOT WATCH", "internet"),
    # --- meme wildcards
    "cheems":         ("CHEEMS", G2.cheems, "VERY CONTAIN", "meme"),
    "gerald":         ("GERALD", G2.printer, "OFFICE PRINTER", "meme"),
    "goose":          ("THE GOOSE", G.goose, "THREAT: EXTREME", "meme"),
    "toast":          ("SUSPICIOUS TOAST", G3.toast, "DO NOT BUTTER", "meme"),
    "furby":          ("HAUNTED FURBY", G3.furby, "IT NEVER TURNS OFF", "meme"),
    "whiskers":       ("MR. WHISKERS", M.cat, "THREAT: EXTREME", "meme"),
    "duck":           ("THE DUCK", M.duck, "DO NOT SQUEEZE", "meme"),
}

HISTORY = os.path.join(HERE, "history.json")

def history():
    return json.load(open(HISTORY)) if os.path.exists(HISTORY) else {}

def shown_before(hist, episode):
    return {c for ep, rec in hist.items() if ep != episode for c in rec["cells"] + [rec["breach"]]}

def pick_lineup(episode, breach, n=16, fresh=(2, 3), stop=None, hist=None):
    """16 hallway cells for `episode` (deterministic per episode). The breached monster's cell is empty
    (drawn by the episode) and sits at `stop`. Returns [(id, name, draw|None, tag), ...]."""
    hist = history() if hist is None else hist
    rng = random.Random(f"lights-out-files/{episode}")
    seen = shown_before(hist, episode)
    pool = [c for c in VAULT if c != breach]
    new = [c for c in pool if c not in seen]
    old = [c for c in pool if c in seen]
    rng.shuffle(new); rng.shuffle(old)
    k = min(len(new), rng.randint(*fresh)) if seen else min(len(new), n - 1)
    # keep the last 2 episodes' cells mostly out, so repeat viewers see a different hallway
    recent = {c for ep in sorted(hist)[-2:] if ep != episode for c in hist[ep]["cells"]}
    old.sort(key=lambda c: c in recent)
    cells = new[:k] + old[:n - 1 - k]
    if len(cells) < n - 1:
        cells += [c for c in new[k:] if c not in cells][:n - 1 - len(cells)]
    rng.shuffle(cells)
    stop = rng.randint(9, n - 2) if stop is None else stop
    cells.insert(stop, breach)
    out = []
    for c in cells:
        name, fn, tag, _ = VAULT[c]
        out.append((c, name, None if c == breach else fn, tag))
    return out, stop, cells[:stop] + cells[stop + 1:], new[:k]

def record(episode, breach, cells):
    hist = history()
    hist[episode] = {"breach": breach, "cells": cells}
    json.dump(hist, open(HISTORY, "w"), indent=1, sort_keys=True)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "list":
        hist = history()
        first = {}
        for ep in sorted(hist):
            for c in hist[ep]["cells"] + [hist[ep]["breach"]]:
                first.setdefault(c, ep)
        for c, (name, _, tag, kind) in VAULT.items():
            print(f"{c:15s} {name:22s} {kind:9s} {tag:22s} {first.get(c, '-')}")
        print(len(VAULT), "characters")
    elif a[0] == "pick":
        ep = a[1]; br = a[a.index("--breach") + 1]
        cells, stop, rest, fresh = pick_lineup(ep, br)
        for i, (c, name, fn, tag) in enumerate(cells):
            print(f"{i+1:2d} {name:22s} {'<- BREACHED' if fn is None else ''}{' (new)' if c in fresh else ''}")
        print("stop", stop, "fresh", fresh)
        if "--record" in a:
            record(ep, br, rest); print("recorded", ep)
