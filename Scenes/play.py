import curses
import time
from Scenes.battle_scene import battle_scene
from Utils import STORY, TYPE_SPEED, _draw_prompt

def type_text(stdscr: curses.window, row: int, col: int, text: str) -> int | None:
    '''
    Type one line and return immediately when Enter or q is pressed.
    '''
    height, width = stdscr.getmaxyx()
    if row < 0 or row >= height or col >= width - 1:
        return None

    # Drawing enumeration and looping logic, going at TYPE_SPEED
    for index, letter in enumerate(text):
        x = col + index
        if x >= width - 1:
            break
        try:
            stdscr.addch(row, x, letter)
        except curses.error:
            pass
        stdscr.refresh()

        key = stdscr.getch()
        if key in (curses.KEY_ENTER, 10, 13) or key == ord("q"):
            return key
        time.sleep(TYPE_SPEED)
    return None

def play(stdscr: curses.window):
    '''
    Show the story intro; Enter can skip directly to the battle.
    '''
    stdscr.erase()
    height, width = stdscr.getmaxyx()
    start_row = max(1, (height - len(STORY)) // 2 - 1)
    story_width = max(len(line) for line in STORY)
    start_col = max(0, (width - story_width) // 2)
    stdscr.keypad(True)
    _draw_prompt(stdscr, "Press Enter to skip to the battle.")

    skipped = False
    stdscr.nodelay(True)
    try:
        for index, line in enumerate(STORY):
            row = start_row + index
            col = start_col
            if row >= height - 3:
                break

            key = type_text(stdscr, row, col, line)
            
            # Allow player to skip dialouge
            if key in (curses.KEY_ENTER, 10, 13):
                skipped = True
                break
            if key == ord("q"):
                return
            time.sleep(TYPE_SPEED)
    finally:
        stdscr.nodelay(False)

    # Player not skip dialouge, allow to go to battle screen.
    if not skipped:
        while True:
            key = stdscr.getch()
            if key in (curses.KEY_ENTER, 10, 13):
                break
            if key == ord("q"):
                return

    battle_scene(stdscr)