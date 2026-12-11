import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "local-development-key-change-before-deploy")
    DATABASE = BASE_DIR / "instance" / "music_player.sqlite3"
    TEMPLATES_AUTO_RELOAD = True
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024
