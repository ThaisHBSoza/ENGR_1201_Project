import curses
from Utils import CREDITS, exit_control, _draw_centered_lines

def credits(stdscr: curses.window, win_condition: str = ""):
    '''
    Show the credits, optionally displaying the result of the battle.
    '''
    norm = win_condition.strip().lower()
    if norm == "won":
        header = "-- You Won! --"
    elif norm == "lost":
        header = "-- You Lost! --"
    else:
        header = ""

    height, width = stdscr.getmaxyx()
    _draw_centered_lines(stdscr, CREDITS, header=header)
    exit_control(stdscr, height, width)
