import curses


  
CONTROLS = [
    "CONTROLS",
    
]
def controls(stdscr: curses.window):
    '''
    Shows the controls to the player on how to navigate
    the game and gives an initial guide on fighting.
    '''
   
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    #I need Python to give me the position (i) and text at that position (line). 
    for i, line in enumerate(CREDITS):
        #This allows every line to have its own row. 
        #Like the first line will be on the first row,
        #and the second line on the second row. 
        row = 1 + i
        #This allows the text to be centered 
        col = max(0,(width -len(line)) // 2)
        #Drawing past the bottom will crash the program.
        if row >= height -1:
            break
        #This keeps text from continuing past the right edge.
        stdscr.addstr(row, col, line[:width -1])
    #This appears on the top-left corner.
    stdscr.addstr(0, 0, "Press 'q' to exit.")
    #Let's the player see the text 
    stdscr.refresh()
    #As long as player doesn't press 'q', nothing happens.
    while stdscr.getch() != ord("q"):
        pass

    return