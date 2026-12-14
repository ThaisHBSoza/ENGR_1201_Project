from Scenes.battle_scene import battle_scene
from Utils import STORY, TYPE_SPEED
import curses
import time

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
    height, width = stdscr.getmaxyx()
    
    go_to_fight_text = "Go to fight scene by pressing enter."
    
    # Get window dimensions to align the text
    total_height = len(STORY) + 2
    start_row = (height - total_height) // 2
    longest_line = max(len(line) for line in STORY)
    start_col = (width - longest_line) // 2

    # # Type out story, one line at a time
    # for row, line in enumerate(STORY):
    #     type_text(stdscr, start_row + row, start_col, line)

    # Center the prompt beneath the story
    prompt_col = (width - len(go_to_fight_text)) // 2

    stdscr.addstr(start_row + len(STORY) + 1, prompt_col, go_to_fight_text, curses.A_REVERSE)
    stdscr.refresh()

    # Initialize the battle
    while True:
        key = stdscr.getch()
        
        if key in (curses.KEY_ENTER, 10, 13):
            #TODO implement the functionality to allow the player to skip the dialouge and go straight to battle
            #There's also somewhat of a bug with this one
            battle_scene(stdscr)
            
            return