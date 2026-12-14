import curses
import textwrap
import time
from Scripts import BattleSystem
from Utils import KNIGHT, WEREWOLF

def _safe_addstr(
    stdscr: curses.window,
    row: int,
    col: int,
    value: str,
    attr: int = curses.A_NORMAL,
    max_chars: int | None = None
):
    '''
    Draw text only inside the current terminal bounds.
    '''
    height, width = stdscr.getmaxyx()
    if row < 0 or row >= height or col < 0 or col >= width - 1:
        return

    available = width - col - 1
    if max_chars is not None:
        available = min(available, max_chars)
    visible = str(value)[:available]
    if not visible:
        return
    try:
        stdscr.addnstr(row, col, visible, len(visible), attr)
    except curses.error:
        # A terminal can be resized between getmaxyx() and addnstr().
        pass


def _draw_centered(stdscr: curses.window, row: int, value: str, attr: int = curses.A_NORMAL):
    '''
    Center the windows.
    '''
    _, width = stdscr.getmaxyx()
    visible = str(value)[: max(0, width - 1)]
    col = max(0, (width - len(visible)) // 2)
    _safe_addstr(stdscr, row, col, visible, attr)
    

def _draw_centered_lines(stdscr: curses.window, lines: list[str], header: str = "") -> None:
    '''
    Clear the screen and draw a list of centered lines without clipping errors.
    '''
    stdscr.erase()
    height, _ = stdscr.getmaxyx()
    start_row = 1

    if header:
        _draw_centered(stdscr, 0, header, curses.A_BOLD)
        start_row = 2

    for index, line in enumerate(lines):
        row = start_row + index
        if row >= height - 1:
            break
        _draw_centered(stdscr, row, line)

    stdscr.refresh()
    

def _draw_prompt(stdscr: curses.window, msg: str):
    '''
    Draw the prompt of input arguments to screen.
    '''
    height, width = stdscr.getmaxyx()
    if height <= 0 or width <= 1:
        return
    visible = msg[: width - 1]
    col = max(0, (width - len(visible)) // 2)
    try:
        stdscr.addnstr(height - 2, col, visible, width - col - 1, curses.A_REVERSE)
    except curses.error:
        pass
    stdscr.refresh()


def _hp_text(character: str, current: int, total: int, column_width: int) -> str:
    '''
    Draw the health display for the knight and werewolf.
    '''
    bar_width = max(4, min(12, column_width // 5))
    filled = round(bar_width * current / total) if total else 0
    bar = "#" * filled + "-" * (bar_width - filled)
    return f"{character} HP [{bar}] {current}/{total}"


def _draw_art(
    stdscr: curses.window,
    art: str,
    left: int,
    right: int,
    top: int,
    bottom: int,
    visible: bool,
):
    '''
    Draw the ASCII art for the knight and werewolf.
    '''
    if not visible or bottom < top:
        return

    lines = art.splitlines()
    
    art_height = len(lines)
    start_row = top + max(0, (bottom - top + 1 - art_height) // 2)
    
    art_width = max((len(line) for line in lines), default=0)
    column_width = max(1, right - left)
    start_col = left + max(0, (column_width - art_width) // 2)

    for index, line in enumerate(lines):
        row = start_row + index
        if row > bottom:
            break
        if row >= top:
            _safe_addstr(stdscr, row, start_col, line, max_chars=max(1, right - start_col))


def _draw_battle(
    stdscr: curses.window,
    battle: BattleSystem,
    selected_action: int,
    msgs: list[str] = [],
    show_player: bool = True,
    show_boss: bool = True,
):
    '''
    Draw the menu options, `attack or quit`, for the battle scene.
    '''
    stdscr.erase()
    height, width = stdscr.getmaxyx()
    midpoint = width // 2
    left_width = max(1, midpoint - 2)
    right_start = midpoint + 2
    right_width = max(1, width - right_start)

    _draw_centered(stdscr, 0, "Press 'q' to return to the menu", curses.A_REVERSE)

    # Draw Player
    _safe_addstr(stdscr, 2, 24, _hp_text(
        battle.player.character, battle.player.current_hp, battle.player.total_hp, left_width
    ), curses.A_BOLD, max_chars=left_width)
    # Draw Boss
    _safe_addstr(stdscr, 2, right_start + 19, _hp_text(
        "Werewolf", battle.boss.current_hp, battle.boss.total_hp, right_width
    ), curses.A_BOLD, max_chars=right_width)

    menu_top = max(0, height - 5)
    msg_top = max(4, menu_top - 3)
    art_top = 3
    art_bottom = msg_top

    # ASCII art
    _draw_art(stdscr, KNIGHT, 0, midpoint, art_top, art_bottom, show_player)
    _draw_art(stdscr, WEREWOLF, midpoint, width, art_top, art_bottom, show_boss)

    # Menu drawing
    msg_rows = max(0, menu_top - msg_top - 1)
    wrapped_msgs: list[str] = []
    wrap_width = max(10, width - 4)
    for msg in msgs:
        wrapped_msgs.extend(textwrap.wrap(msg, width=wrap_width) or [""])
    for index, msg in enumerate(wrapped_msgs[-msg_rows:] if msg_rows else []):
        _draw_centered(stdscr, msg_top + index + 1, msg)

    # Attack choices logic and selection
    choices = [
        "Attack",
        f"Health Potion ({battle.player.inventory.hp_potions} left)",
        f"Defense Potion ({battle.player.inventory.defense_potions} left)",
    ]
    for index, choice in enumerate(choices):
        attr = curses.A_REVERSE if index == selected_action else curses.A_NORMAL
        _draw_centered(stdscr, menu_top + index, f"{choice}", attr)

    _draw_centered(stdscr, height - 1, "Use Up/Down Arrows to Navigate Options | Enter to Execute")
    stdscr.refresh()


def _flash_hits(
    stdscr: curses.window,
    battle: BattleSystem,
    selected_action: int,
    msgs: list[str],
    player_hit: bool,
    boss_hit: bool
):
    '''
    Blink each character that was hit, then leave living characters visible.
    '''
    if not (player_hit or boss_hit):
        return

    # Four on/off cycles at 0.3 seconds per phase produce a 2.4-second flash.
    for _ in range(4):
        _draw_battle(stdscr, battle, selected_action, msgs, True, True)
        time.sleep(0.3)
        _draw_battle(
            stdscr,
            battle,
            selected_action,
            msgs,
            show_player=not player_hit,
            show_boss=not boss_hit,
        )
        time.sleep(0.3)

    _draw_battle(
        stdscr,
        battle,
        selected_action,
        msgs,
        show_player=battle.player.is_alive,
        show_boss=battle.boss.is_alive,
    )