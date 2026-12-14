import curses

def exit_control(stdscr: curses.window, height, width):
    '''
    Utility to exit the current screen to the previous
    by pressing enter.
    '''
    #Display exit instructions
    exit_text = "Press Enter to Return to Menu"
    exit_row = height - 10
    exit_col = max(0, (width - len(exit_text)) // 2)
    
    stdscr.addstr(exit_row, exit_col, exit_text, curses.A_REVERSE)
    
    #Let's the player see the text 
    stdscr.refresh()
    
    #Allow player to return back to menu
    while True:
        key = stdscr.getch()
        
        if key in (curses.KEY_ENTER, 10, 13):
            return