import curses

CREDITS = [
    "CREDITS",
    "",
    "Developers:",
    "Heather Blandon",
    "Kyle Smith",
    "",
    "Music (from Pixabay):",
    "8-bit",
    "Church",
    "The Return of the 8-bit Era",
    "",
    "Title ASCII art made with:",
    "asciiart.eu/text-to-ascii-art",
    "",
    "Other ASCII art made with:",
    "Pinterest - Ghoulish Endeavors",
    "https://www.asciiart.eu/image-to-ascii",
    "",
    "Tools used:",
    "VS Code, GitHub Desktop",
    "",
    "Thanks for playing!",
    "",
]

def credits(stdscr: curses.window):
    '''
    Scene to provide credit of our sources and assets. Allow the player to be able to
    go back to the title screen. This is also the scene that gets played when we defeat
    the werewolf.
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