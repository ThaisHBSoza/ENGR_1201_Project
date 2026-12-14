import curses
from Utils import MENU_ITEMS, TITLE, general_bgm
from Scenes import SCENES

def draw_menu(stdscr: curses.window, selected_idx: int):
    # Initial conditions for the terminal window screen
    stdscr.clear()
    height, width = stdscr.getmaxyx()

    # Turns the ASCII Title into a list with a line per item
    title_lines = TITLE.splitlines()

    # Finds the max width of the Title and centers it
    title_y = 1
    title_x = max(0, (width - max(len(line) for line in title_lines)) // 2)

    # Get deminsions needed for the title
    for i, line in enumerate(title_lines):
        y = title_y + i
        
        # Prevents row from going past the bottom
        if y >= height - 1:
            break
        
        # Cut any line that is too wide for the window
        line = line[:width - title_x - 1]

        stdscr.addstr(y, title_x, line, curses.A_BOLD)

    # Get deminsions needed for menu items; menu is below title
    for idx, item in enumerate(MENU_ITEMS):
        y = 3 + len(title_lines) + idx
        x = max(0, (width - len(item)) // 2)
        if y >= height - 1:
            break
        
        # Highlight on, draw, highlight off
        if idx == selected_idx:
            stdscr.attron(curses.A_REVERSE)
            stdscr.addstr(y, x, item)
            stdscr.attroff(curses.A_REVERSE)
        else:
            stdscr.addstr(y, x, item)

    stdscr.refresh()

def run_menu(stdscr: curses.window):
    # Hide blinking cursor
    curses.curs_set(0)
    
    # Arrow keys work
    stdscr.keypad(True)
    selected_idx = 0
    
    # Play music
    general_bgm.play()

    # Check user input for navigation controls
    while True:
        draw_menu(stdscr, selected_idx)
        key = stdscr.getch()
        
        # Highlight goes up & down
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