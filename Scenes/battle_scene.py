from Utils import general_bgm, boss_bgm
from Scenes.credits import credits
from Scripts import Boss, Player
import curses

def battle_scene(stdscr: curses.window):
    '''
    Scene used for battling the boss for our player.
    '''
    # Stop general, play boss
    general_bgm.stop()
    boss_bgm.play()
    
    # Determine if the player wins or loses
    win_condition = ""
    
    # Allow the player to go back to the menu at any time
    stdscr.clear()
    stdscr.addstr(0, 0, "Press 'q' to return to menu.", curses.A_REVERSE)
    stdscr.refresh()

    #TODO: call the boss and player

    while True:
        #TODO where the boss and fighting logic will live
        
        key = stdscr.getch()

        if key == ord("q"):
            break

    # Stop boss music and replay general music
    boss_bgm.stop()
    general_bgm.play()
    
    #TODO: go to credits scene
    # credits(stdscr, win_condition)
    return