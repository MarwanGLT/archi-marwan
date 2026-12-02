#!/usr/bin/env python3
"""Convertit des sous-titres YouTube .vtt (yt-dlp) en texte propre, sans doublons.

Usage :
    python vtt2txt.py <fichier.vtt | dossier> [--timestamps] [--interval 30] [--out DOSSIER] [-v]
"""

import argparse
import logging
import re
import sys
from pathlib import Path

LOG = logging.getLogger("vtt2txt")

TIME_RE = re.compile(
    r"^(\d{2}):(\d{2}):(\d{2})[.,](\d{3})\s+-->\s+(\d{2}):(\d{2}):(\d{2})[.,](\d{3})"
)
TAG_RE = re.compile(r"<[^>]+>")


def parse_args(argv):
    p = argparse.ArgumentParser(description="Convertit des .vtt en .txt lisibles.")
    p.add_argument("source", type=Path, help="Fichier .vtt ou dossier contenant des .vtt")
    p.add_argument("--timestamps", action="store_true", help="Ajoute un repère [mm:ss] régulier")
    p.add_argument("--interval", type=int, default=30, help="Secondes entre deux repères (défaut 30)")
    p.add_argument("--out", type=Path, default=None, help="Dossier de sortie (défaut : à côté du .vtt)")
    p.add_argument("-v", "--verbose", action="store_true", help="Logs détaillés")
    args = p.parse_args(argv)
    if args.interval <= 0:
        p.error("--interval doit être supérieur à 0")
    return args


def fmt(seconds):
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def parse_vtt(path):
    """Retourne une liste de (début_en_secondes, texte) sans les répétitions des sous-titres auto."""
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise RuntimeError(f"Lecture impossible : {path} ({exc})") from exc

    cues = []
    start = None
    buf = []
    for line in raw.splitlines():
        line = line.strip()
        m = TIME_RE.match(line)
        if m:
            if start is not None and buf:
                cues.append((start, buf))
            hh, mm, ss, ms = (int(x) for x in m.groups()[:4])
            start = hh * 3600 + mm * 60 + ss + ms / 1000
            buf = []
        elif not line:
            if start is not None and buf:
                cues.append((start, buf))
            start, buf = None, []
        elif start is not None:
            text = TAG_RE.sub("", line).replace("&nbsp;", " ").replace("&amp;", "&").strip()
            if text:
                buf.append(text)
    if start is not None and buf:
        cues.append((start, buf))

    out = []
    seen_last = ""
    for t, lines in cues:
        for text in lines:
            if text == seen_last:
                continue
            if out and text.startswith(out[-1][1]) and len(text) > len(out[-1][1]):
                out[-1] = (out[-1][0], text)
            elif out and out[-1][1].endswith(text):
                pass
            else:
                out.append((t, text))
            seen_last = text
    return out


def render(lines, timestamps, interval):
    if not lines:
        return ""
    parts = []
    next_mark = 0.0
    paragraph = []
    for t, text in lines:
        if timestamps and t >= next_mark:
            if paragraph:
                parts.append(" ".join(paragraph))
                paragraph = []
            parts.append(f"\n[{fmt(t)}]")
            while next_mark <= t:
                next_mark += interval
        paragraph.append(text)
    if paragraph:
        parts.append(" ".join(paragraph))
    return re.sub(r"\s+\n", "\n", "\n".join(parts)).strip() + "\n"


def convert(path, out_dir, timestamps, interval):
    lines = parse_vtt(path)
    target_dir = out_dir or path.parent
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / (path.name[: -len(".vtt")] + ".txt")
    target.write_text(render(lines, timestamps, interval), encoding="utf-8")
    LOG.info("%s -> %s (%d segments)", path.name, target, len(lines))
    return target


def main(argv=None):
    args = parse_args(argv if argv is not None else sys.argv[1:])
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )
    src = args.source
    if not src.exists():
        LOG.error("Introuvable : %s", src)
        return 2
    files = sorted(src.glob("*.vtt")) if src.is_dir() else [src]
    if not files:
        LOG.error("Aucun fichier .vtt dans %s", src)
        return 1
    errors = 0
    for f in files:
        try:
            convert(f, args.out, args.timestamps, args.interval)
        except RuntimeError as exc:
            LOG.error("%s", exc)
            errors += 1
    LOG.info("Terminé : %d converti(s), %d erreur(s)", len(files) - errors, errors)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
