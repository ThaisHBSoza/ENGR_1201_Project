from Scenes.battle_scene import battle_scene
from Utils import STORY, TYPING_SPEED
import curses
import time

def play(stdscr: curses.window):
    '''
    Scene where the player gets introduced the setting
    of the game.
    '''
    stdscr.clear()
    stdscr.addstr(0, 0, "Go to fight scene by pressing enter.")
    stdscr.refresh()

    # Initialize the battle
    while True:
        key = stdscr.getch()
        
        if key in (curses.KEY_ENTER, 10, 13):
            # Allow the player to skip the dialouge and go straight to battle
            battle_scene(stdscr)
            
            return