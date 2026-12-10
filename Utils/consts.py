from pathlib import Path

# World Constants
MENU_ITEMS = [
    "Play",
    "Controls",
    "Credits",
    "Exit"
]

TYPING_SPEED = 0.05

GENERAL_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "general-music.mp3"

BOSS_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "boss-music.mp3"