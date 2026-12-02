"""Briques communes du bureau du QG : chemins, verrou, statut, configuration."""

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

BUREAU = Path(__file__).resolve().parent
RACINE = BUREAU.parent
STATUS = BUREAU / "status.json"
NOTES = BUREAU / "notes.json"
CONVS = BUREAU / "conversations"
LOCK = BUREAU / "status.lock"
JOURNAL_MAX = 60


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def short(text, limit=90):
    text = " ".join(str(text or "").split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


class FileLock:
    """Verrou par fichier exclusif, compatible Windows et Linux, avec reprise des verrous périmés."""

    def __init__(self, path=LOCK, timeout=5.0):
        self.path = Path(path)
        self.timeout = timeout
        self.fd = None

    def __enter__(self):
        deadline = time.monotonic() + self.timeout
        while True:
            try:
                self.fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                return self
            except FileExistsError:
                try:
                    if time.time() - self.path.stat().st_mtime > 10:
                        self.path.unlink()
                        continue
                except FileNotFoundError:
                    continue
                if time.monotonic() > deadline:
                    raise TimeoutError(f"Verrou occupé : {self.path}")
                time.sleep(0.03)

    def __exit__(self, *exc):
        if self.fd is not None:
            os.close(self.fd)
        try:
            self.path.unlink()
        except FileNotFoundError:
            pass


def read_json(path, default):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return data if isinstance(data, type(default)) else default
    except (OSError, json.JSONDecodeError):
        return default


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    for _ in range(20):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:  # Windows : fichier lu au même instant
            time.sleep(0.05)
    os.replace(tmp, path)


def empty_status():
    return {"maj": now_iso(), "mission": None, "agents": {}, "journal": [], "reunion": None}


def load_status():
    data = read_json(STATUS, {})
    base = empty_status()
    base.update(data)
    return base


def update_status(fn):
    """Applique fn(status) sous verrou puis enregistre. Retourne ce que fn retourne."""
    with FileLock():
        data = load_status()
        result = fn(data)
        data["maj"] = now_iso()
        write_json(STATUS, data)
        return result


def log_event(data, agent, msg):
    data.setdefault("journal", []).insert(0, {"t": now_iso(), "agent": agent, "msg": short(msg, 160)})
    del data["journal"][JOURNAL_MAX:]


def load_config():
    return read_json(BUREAU / "agents.json", {"agents": [], "salles": [], "pieces_communes": {}})


def agent_ids():
    return [a["id"] for a in load_config()["agents"]]
