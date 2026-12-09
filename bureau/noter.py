#!/usr/bin/env python3
"""Enregistre dans le classement Elo les contrôles d'Hugo d'une ou plusieurs missions.
Usage : python noter.py [--no-ceo] <dossier_mission> [<dossier_mission> ...]
À lancer à la fin d'une mission (archives/<pole>/<ID>/ ou travaux/en-cours/<ID>/)."""
import sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import notation

def noter(dossier, ceo=True):
    n = 0
    for f in sorted(glob.glob(os.path.join(dossier, "controle-*.md"))):
        note = notation.extraire_note(open(f, encoding="utf-8", errors="replace").read())
        if note:
            r = notation.enregistrer_controle(note)
            if r:
                n += 1
                print(f"  noté {r[0]} (delta {r[1]:+.1f})")
    if ceo and os.path.exists(os.path.join(dossier, "livrable-final.md")):
        notation.enregistrer_ceo(True)
    print(f"{n} contrôle(s) enregistré(s) — {dossier}")
    return n

if __name__ == "__main__":
    ceo = "--no-ceo" not in sys.argv
    for d in [a for a in sys.argv[1:] if not a.startswith("--")]:
        noter(d, ceo)
