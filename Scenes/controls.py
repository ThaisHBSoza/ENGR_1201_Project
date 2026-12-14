from Utils import CONTROLS, exit_control
import curses

def controls(stdscr: curses.window):
    '''
    Shows the controls to the player on how to navigate
    the game and gives an initial guide on fighting.
    '''
    #TODO might consider writing the following as a function too; same as credits.py
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    #I need Python to give me the position (i) and text at that position (line). 
    for i, line in enumerate(CONTROLS):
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
        
    #Display exit instructions
    exit_control(stdscr, height, width)