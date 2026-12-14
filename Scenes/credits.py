from Utils import CREDITS, exit_control
import curses

def credits(stdscr: curses.window, win_condition: str = ""):
    '''
    Scene to provide credit of our sources and assets. Allow the player to be able to
    go back to the title screen. This is also the scene that gets played when we defeat
    the werewolf.
    '''
    #TODO might consider writing the following as a function too; same as controls.py
    stdscr.clear()
    height, width = stdscr.getmaxyx()
    #I need Python to give me the position (i) and text at that position (line).
    #TODO: when coming to credits from battle, should display win or lose at the top
    #use 'win_condition' for this
    for i, line in enumerate(CREDITS):
        #This allows every line to have its own row. 
        #Like the first line will be on the first row,
        #and the second line on the second row. 
        row = 1 + i
        #This allows the text to be centered 
        col = max(0, (width - len(line)) // 2)
        #Drawing past the bottom will crash the program.
        if row >= height - 1:
            break
        #This keeps text from continuing past the right edge.
        stdscr.addstr(row, col, line[:width - 1])
        
    #Display exit instructions
    exit_control(stdscr, height, width)