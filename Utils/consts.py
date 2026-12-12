from pathlib import Path

TITLE = r'''
 .--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--. 
/ .. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \
\ \/\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ \/ /
 \/ /`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'\/ / 
 / /\                                                                                    / /\ 
/ /\ \    ____                        _  __        __                          _  __    / /\ \
\ \/ /   / ___|   _ _ __ ___  ___  __| | \ \      / /__ _ __ _____      _____ | |/ _|   \ \/ /
 \/ /   | |  | | | | '__/ __|/ _ \/ _` |  \ \ /\ / / _ \ '__/ _ \ \ /\ / / _ \| | |_     \/ / 
 / /\   | |__| |_| | |  \__ \  __/ (_| |   \ V  V /  __/ | |  __/\ V  V / (_) | |  _|    / /\ 
/ /\ \   \____\__,_|_|  |___/\___|\__,_|    \_/\_/ \___|_|  \___| \_/\_/ \___/|_|_|     / /\ \
\ \/ /                                                                                  \ \/ /
 \/ /                                                                                    \/ / 
 / /\.--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--./ /\ 
/ /\ \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \/\ \
\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `' /
 `--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--' 
'''

WEREWOLF = r'''

'''

KNIGHT = r'''

'''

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

STORY = [
    "This is the start of the story dialogue",
    "and introduce the game. This is a placeholder",
    "to test the game's typing functionality."
]

TYPING_SPEED = 0.05

GENERAL_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "general-music.mp3"

BOSS_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "boss-music.mp3"