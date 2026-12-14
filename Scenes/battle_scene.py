import curses
import time
from Scenes.credits import credits
from Scripts import BattleSystem, Boss, Player
from Utils import (
    ACTIONS,
    _draw_battle,
    _flash_hits,
    boss_bgm,
    general_bgm,
    player_dmg_sfx
)

def battle_scene(stdscr: curses.window):
    '''
    Run the turn-based fight and show the credits when it ends.
    '''
    # BEGIN initializations
    general_bgm.stop()
    boss_bgm.play()

    player = Player()
    boss = Boss()
    battle = BattleSystem(player, boss)
    selected_action = 0
    outcome = None

    stdscr.keypad(True)
    try:
        curses.curs_set(0)
    except curses.error:
        pass

    # END initializations
    try:
        # Draw battle and control turn based battle systeming
        while True: 
            _draw_battle(stdscr, battle, selected_action)
            key = stdscr.getch()

            if key == ord("q"):
                break
            if key == curses.KEY_UP:
                selected_action = (selected_action - 1) % len(ACTIONS)
                continue
            if key == curses.KEY_DOWN:
                selected_action = (selected_action + 1) % len(ACTIONS)
                continue

            action = None
            if key in (curses.KEY_ENTER, 10, 13):
                action = ACTIONS[selected_action]

            if action is None:
                continue

            turn = battle.perform_action(action)
            msgs = turn.msgs
            if turn.player_hit and player_dmg_sfx is not None:
                player_dmg_sfx.play()

            if turn.turn_taken:
                _flash_hits(
                    stdscr,
                    battle,
                    selected_action,
                    msgs,
                    player_hit=turn.player_hit,
                    boss_hit=turn.boss_hit,
                )

            # Get battle outcome, use for credits()
            outcome = battle.outcome

            if outcome is not None:
                _draw_battle(
                    stdscr,
                    battle,
                    selected_action,
                    msgs,
                    show_player=player.is_alive,
                    show_boss=boss.is_alive,
                )
                time.sleep(1.0)
                break
    finally:
        # Music control
        boss_bgm.stop()
        general_bgm.play()

    # Check outcome, go to credits
    if outcome is not None:
        credits(stdscr, outcome)
