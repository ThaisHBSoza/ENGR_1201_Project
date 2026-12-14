from just_playback import Playback
from Utils.consts import PLAYER_DAMAGED

def fetch_sfx():
    '''
    Fetch sound effect assets from the "Assets" folder
    and configure them to be played during scenes.
    '''
    if PLAYER_DAMAGED.exists():
        return Playback(str(PLAYER_DAMAGED))
    return None

player_dmg_sfx = fetch_sfx()
