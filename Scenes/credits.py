import curses

CREDITS = [
    "CREDITS",
    "",
    "Developers:"
    "Heather Blandon",
    "Kyle Smith",
    "Music (from Pixabay):",
    "8-bit",
    "Church",
    "The Return of the 8-bit Era",
    "",
    "Title ASCII art made with:",
    "asciiart.eu/text-to-ascii-art",
    "",
    "Tools used:",
    "VS Code, GitHub Desktop",
    "",
    "Thanks for playing!",
    "",
    "Press 'q' to exit.",
]

def credits(stdscr: curses.window):
    '''
    Scene to provide credit of our sources and assets. Allow the player to be able to
    go back to the title screen. This is also the scene that gets played when we defeat
    the werewolf.
    '''
   


    stdscr.clear()
    height, width = stdscr.getmaxyx()

    for i, line in enumerate(CREDITS):
        y = 1 + i
        x = max(0,(width -len(line)) // 2)

    stdscr.addstr(0, 0, "Press 'q' to exit.")
    stdscr.refresh()

    while stdscr.getch() != ord("q"):
        pass
    
    return