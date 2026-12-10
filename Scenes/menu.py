from Utils import MENU_ITEMS, general_bgm
from Scenes import SCENES
import curses

def draw_menu(stdscr: curses.window, selected_idx: int):
    stdscr.clear()
    height, width = stdscr.getmaxyx()

    title = r'''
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
    title_lines = title.splitlines()

    title_y = 1
    title_x = max(0, (width - max(len(line) for line in title_lines)) // 2)

    for i, line in enumerate(title_lines):
        y = title_y + i

        if y >= height - 1:
            break

        line = line[:width - title_x - 1]

        stdscr.addstr(y, title_x, line, curses.A_BOLD)

    for idx, item in enumerate(MENU_ITEMS):
        y = 3 + len(title_lines) + idx
        x = max(0, (width - len(item)) // 2)
        if y >= height - 1:
            break
        if idx == selected_idx:
            stdscr.attron(curses.A_REVERSE)
            stdscr.addstr(y, x, item)
            stdscr.attroff(curses.A_REVERSE)
        else:
            stdscr.addstr(y, x, item)

    stdscr.refresh()

def run_menu(stdscr: curses.window):
    curses.curs_set(0)
    stdscr.keypad(True)
    selected_idx = 0
    
    # Play music
    general_bgm.play()

    while True:
        draw_menu(stdscr, selected_idx)
        key = stdscr.getch()

        if key == curses.KEY_UP:
            selected_idx = (selected_idx - 1) % len(MENU_ITEMS)
        elif key == curses.KEY_DOWN:
            selected_idx = (selected_idx + 1) % len(MENU_ITEMS)
        elif key in (curses.KEY_ENTER, 10, 13):
            # Choose the scene from `choice`
            SCENES[selected_idx](stdscr)

def menu():
    '''
    Initial screen the player sees when running our game. Should show
    the following options in this order:\n
    Play\n
    Controls\n
    Credits\n
    Exit
    '''
    curses.wrapper(run_menu)