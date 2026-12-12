from just_playback import Playback
from Utils.consts import GENERAL_MUSIC, BOSS_MUSIC

def fetch_music():
    '''
    Fetch music assets from the "Assets" folder
    and configure them to be played during scenes.
    '''
    general_bgm = Playback(GENERAL_MUSIC)
    boss_bgm = Playback(BOSS_MUSIC)
    
    # Music settings
    general_bgm.loop_at_end(True)
    boss_bgm.loop_at_end(True)
    
    return general_bgm, boss_bgm

general_bgm, boss_bgm = fetch_music()