from pathlib import Path

# World Constants
MENU_ITEMS = [
    "Play",
    "Controls",
    "Credits",
    "Exit"
]

CREDITS = [
    "CREDITS",
    "",
    "Developers:",
    "Heather Blandon",
    "Kyle Smith",
    "",
    "Music (from Pixabay):",
    "8-bit",
    "Church",
    "The Return of the 8-bit Era",
    "",
    "Title ASCII art made with:",
    "asciiart.eu/text-to-ascii-art",
    "",
    "Other ASCII art made with:",
    "Pinterest - Ghoulish Endeavors",
    "https://www.asciiart.eu/image-to-ascii",
    "",
    "Tools used:",
    "VS Code, GitHub Desktop",
    "",
    "Thanks for playing!",
    "",
]

TYPING_SPEED = 0.05

GENERAL_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "general-music.mp3"

BOSS_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "boss-music.mp3"