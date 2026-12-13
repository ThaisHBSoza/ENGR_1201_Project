from Scenes.battle_scene import battle_scene
from Scripts.STORY import STORY
import curses
import time

#Seconds pause after each letter
TYPE_SPEED = 0.05

def type_text(stdscr, row, col, text):
    for i, letter in enumerate(text):
        #writes letters one at a time
        stdscr.addstr(row, col + i, letter)
        stdscr.refresh()
        time.sleep(TYPE_SPEED)

def play(stdscr: curses.window):
    '''
    Scene where the player gets introduced the setting
    of the game.
    '''
    stdscr.clear()
    stdscr.refresh()

#Type out story, a line (row) at a time
    for row, line in enumerate(STORY):
        type_text(stdscr, 2 + row, 2, line)

    stdscr.addstr(len(STORY) + 3, 2, "Go to fight scene by pressing enter.")
    stdscr.refresh()

    # Initialize the battle
    while True:
        key = stdscr.getch()
        
        if key in (curses.KEY_ENTER, 10, 13):
            # Allow the player to skip the dialouge and go straight to battle
            battle_scene(stdscr)
            
            return