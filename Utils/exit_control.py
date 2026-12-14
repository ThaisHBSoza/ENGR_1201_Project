import curses

def exit_control(stdscr: curses.window, height, width):
    '''
    Utility to exit the current screen to the previous
    by pressing enter.
    '''
    # Display exit instructions
    exit_text = "Press Enter to Return to Menu"
    exit_row = max(0, min(height - 1, height - 10))
    exit_col = max(0, (width - len(exit_text)) // 2)

    stdscr.addnstr(exit_row, exit_col, exit_text, max(0, width - exit_col - 1), curses.A_REVERSE)
    stdscr.refresh()

    # Allow player to return back to menu
    while True:
        key = stdscr.getch()
        
        if key in (curses.KEY_ENTER, 10, 13):
            return
