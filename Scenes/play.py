from Utils import general_bgm, boss_bgm
import curses

def play(stdscr: curses.window):
    '''
    Scene where the player gets introduced the setting of the
    game and where the player begins the fight with the werewolf.
    '''
    # Stop general, play boss
    general_bgm.stop()
    boss_bgm.play()
    
    #TODO configure this play scene to introduce the setting
    #of the game and initialize the player's fight with the werewolf
    stdscr.clear()
    stdscr.addstr(0, 0, "Press 'q' to exit.")
    stdscr.refresh()

    while stdscr.getch() != ord("q"):
        pass
    
    return