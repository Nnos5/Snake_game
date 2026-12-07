# storage.py
"""Sauvegarde du record solo dans un fichier JSON."""

import json
import os
import settings


def load_best_score():
    if not os.path.exists(settings.RECORD_FILE):
        return 0
    try:
        with open(settings.RECORD_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return int(data.get("best", 0))
    except (json.JSONDecodeError, ValueError, OSError):
        return 0


def save_best_score(score):
    try:
        with open(settings.RECORD_FILE, "w", encoding="utf-8") as f:
            json.dump({"best": int(score)}, f)
    except OSError:
        pass