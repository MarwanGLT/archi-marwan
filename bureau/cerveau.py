#!/usr/bin/env python3
"""Ajoute un livrable du QG au cerveau Obsidian : eclate le livrable-final en notes reliees
dans memoire/livrables/, et met a jour memoire/livrables.md.
Usage : python bureau/cerveau.py <dossier_mission_archive>"""
import sys, os, re
BUREAU = os.path.dirname(os.path.abspath(__file__))
MEM = os.path.join(os.path.dirname(BUREAU), "memoire")
LIV = os.path.join(MEM, "livrables")

def slug(s):
    s = s.lower()
    for a, b in [("àâä","a"),("éèêë","e"),("îï","i"),("ôö","o"),("ûü","u"),("ç","c")]:
        for c in a: s = s.replace(c, b)
    return (re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "section")[:50]

def atomiser(dossier):
    final = os.path.join(dossier, "livrable-final.md")
    if not os.path.exists(final):
        print("pas de livrable-final.md :", dossier); return
    os.makedirs(LIV, exist_ok=True)
    mid = os.path.basename(dossier.rstrip("/\\"))
    pole = os.path.basename(os.path.dirname(dossier.rstrip("/\\")))
    txt = open(final, encoding="utf-8", errors="replace").read()
    m = re.search(r"(?m)^# (.+)$", txt)
    nom = (m.group(1).split(":")[0].strip() if m else mid)[:40]
    hub = f"L — {nom}"
    if os.path.exists(os.path.join(LIV, hub + ".md")):
        print("deja dans le cerveau :", nom); return
    parts = re.split(r"(?m)^(#{2,3}) +(.+)$", txt)
    liens = []
    for i in range(1, len(parts), 3):
        titre, corps = parts[i+1].strip(), parts[i+2].strip()
        if len(corps) < 30: continue
        fn = f"{slug(nom)}-{len(liens)+1:02d}-{slug(titre)}"
        liens.append(fn)
        open(os.path.join(LIV, fn + ".md"), "w", encoding="utf-8").write(
            f"# {titre}\n\nPartie du livrable [[{hub}]] - pole {pole} - [[livrables]] - [[CERVEAU]]\n\n{corps}\n")
    open(os.path.join(LIV, hub + ".md"), "w", encoding="utf-8").write(
        f"# {hub}\n\nLivrable du QG (pole {pole}). Voir [[livrables]] - [[index]] - [[CERVEAU]].\n\n## Sections\n"
        + "\n".join(f"- [[{l}]]" for l in liens) + "\n")
    idx = os.path.join(MEM, "livrables.md")
    if not os.path.exists(idx):
        open(idx, "w", encoding="utf-8").write("# livrables\n\nTous les travaux du QG. Voir [[projets]] - [[CERVEAU]].\n\n")
    cur = open(idx, encoding="utf-8").read()
    if hub not in cur:
        open(idx, "a", encoding="utf-8").write(f"- [[{hub}]] - {nom} (pole {pole})\n")
    print(f"cerveau : {len(liens)} notes ajoutees pour {nom}")

if __name__ == "__main__":
    for d in sys.argv[1:]:
        atomiser(d)
