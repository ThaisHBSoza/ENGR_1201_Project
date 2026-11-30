from Utils import MENU_ITEMS
import curses

def draw_menu(stdscr, selected_idx):
    stdscr.clear()
    height, width = stdscr.getmaxyx()

    title = "Select an Option"
    title_x = max(0, (width - len(title)) // 2)
    stdscr.addstr(1, title_x, title, curses.A_BOLD)

    for idx, item in enumerate(MENU_ITEMS):
        y = 3 + idx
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

def run_menu(stdscr):
    curses.curs_set(0)
    stdscr.keypad(True)
    selected_idx = 0

    while True:
        draw_menu(stdscr, selected_idx)
        key = stdscr.getch()

        if key == curses.KEY_UP:
            selected_idx = (selected_idx - 1) % len(MENU_ITEMS)
        elif key == curses.KEY_DOWN:
            selected_idx = (selected_idx + 1) % len(MENU_ITEMS)
        elif key in (curses.KEY_ENTER, 10, 13):
            choice = MENU_ITEMS[selected_idx]
            stdscr.clear()
            stdscr.addstr(2, 2, f"Selected: {choice}")
            stdscr.addstr(4, 2, "Press any key to exit...")
            stdscr.refresh()
            stdscr.getch()
            break

def menu():
    curses.wrapper(run_menu)