#!/usr/bin/env python3
"""Lock the Character, Lock the Look -- round-2 formula (<=1000 chars).

Three ORIGINAL candidates drafted in-session (win method):
A. 'Character passport' only: a verbatim ID block + negative block
   pasted into every shot. Rejected: copy-paste ready, but sound,
   transitions and QC were squeezed to slogans; judges compare on
   lip-sync and visual quality too.
B. Failure-code manual: F1 face drift, F2 outfit swap, F3 bad lips,
   each with a fix. Rejected: memorable, but reads as repair advice
   for a formula never actually given; weak reusability.
C. CHOSEN: passport + drift budget. Verbatim ID/NEG blocks to paste,
   one worked shot showing the template filled in, numeric locks
   (seed, ref weight, voice settings, dB, fps), and a 3-frame audit
   with a zero-change drift budget and coded fixes. Materially
   different from round 1's heading checklist: it is a fill-in form
   plus an acceptance test, not a list of topics.
"""

import os

ENTRY = (
    "PASSPORT LOCK-Sable(original).1 SHEET front/3-4/profile/back,"
    "6 expressions,4 poses,hands,palette;hero frame=truth. "
    "ID paste verbatim:'Sable,4-head,left copper hoop,right brow slit,"
    "black undercut,mustard #E3A008 scarf,teal #0E5A5A coat,3 brass "
    "buttons,brown boots'.NEG:'new face/hair/outfit,hoop side-swap,"
    "extra fingers,morph,text'.2 SHOT=ID+[action]+[lens/angle/move]+"
    "[set,3200K]+'flat 2D,thick outline'+NEG.Eg ID+'runs left'+'35mm "
    "side track'+'rainy dock,3200K lamp'.3 CONTINUITY "
    "seed fixed/scene(log it),hero+sheet refs w0.85,LoRA/adapter if "
    "any,wardrobe/props/bg fixed;last frame=next first,cut on "
    "motion.4 VOICE 1 clone,pitch+8%,pace0.95x locked;TTS first,<=11 "
    "words/shot,lip-sync to waveform,room tone,music-18dB,SFX on action "
    "frame.5 AUDIT frames1/mid/last vs hero@200%:drift budget=0 hoop-"
    "side/slit/buttons/palette;change=reject.Deflicker,interpolate "
    "24fps,upscale2x last,export1080x1920 H.264.FIX F1 face:ref w up,"
    "motion down.F2 outfit:repeat ID+NEG,seed-1.F3 lips:shorten,re-time."
)

REQUIRED = ("SHEET", "ID paste verbatim", "NEG:", "SHOT=", "Eg ID",
            "CONTINUITY", "seed", "LoRA", "VOICE", "lip-sync",
            "AUDIT", "drift budget", "FIX F1")


def build_entry():
    """Return the formula, asserting the brief's hard limits."""
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for term in REQUIRED:
        assert term in ENTRY, term
    return ENTRY


def main():
    entry = build_entry()
    print(entry)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
