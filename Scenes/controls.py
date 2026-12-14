import curses
from Utils import CONTROLS, exit_control, _draw_centered_lines

def controls(stdscr: curses.window):
    '''
    Show the instructions for navigating the game.
    '''
    height, width = stdscr.getmaxyx()
    _draw_centered_lines(stdscr, CONTROLS)
    exit_control(stdscr, height, width)
