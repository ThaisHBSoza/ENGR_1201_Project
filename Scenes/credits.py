import curses

def credits(stdscr: curses.window):
    '''
    Scene to provide credit of our sources and assets. Allow the player to be able to
    go back to the title screen. This is also the scene that gets played when we defeat
    the werewolf.
    '''
    # Developers:
    # Heather Blandon
    # Kyle Smith
    
    # Musics Links:
    # (8-bit) https://pixabay.com/music/video-games-8-bit-219384/
    # (Church) https://pixabay.com/music/video-games-church-8bit-174444/
    # (The Return of the 8-bit Era) http://pixabay.com/music/video-games-church-8bit-174444/
    
    # Title ASCII generation tool:
    # https://www.asciiart.eu/text-to-ascii-art
    stdscr.clear()
    stdscr.addstr(0, 0, "Press 'q' to exit.")
    stdscr.refresh()

    while stdscr.getch() != ord("q"):
        pass
    
    return