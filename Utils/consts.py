from pathlib import Path

TITLE = r'''
 .--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--. 
/ .. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \
\ \/\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ \/ /
 \/ /`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'\/ / 
 / /\                                                                                    / /\ 
/ /\ \    ____                        _  __        __                          _  __    / /\ \
\ \/ /   / ___|   _ _ __ ___  ___  __| | \ \      / /__ _ __ _____      _____ | |/ _|   \ \/ /
 \/ /   | |  | | | | '__/ __|/ _ \/ _` |  \ \ /\ / / _ \ '__/ _ \ \ /\ / / _ \| | |_     \/ / 
 / /\   | |__| |_| | |  \__ \  __/ (_| |   \ V  V /  __/ | |  __/\ V  V / (_) | |  _|    / /\ 
/ /\ \   \____\__,_|_|  |___/\___|\__,_|    \_/\_/ \___|_|  \___| \_/\_/ \___/|_|_|     / /\ \
\ \/ /                                                                                  \ \/ /
 \/ /                                                                                    \/ / 
 / /\.--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--./ /\ 
/ /\ \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \/\ \
\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `' /
 `--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--' 
'''

WEREWOLF = r'''
                  :#%
              %%%%%%%%%+
           -%%%%%%%%%%%%%##
          %%%%%%%%%%%%%%%#%%%*
         =%%%%%%%%%%%%%%%%%%%%#
        %%%%%%%%%%%%%%%%%%%%%%%%
       %%%%%%%%%%%%%%%%%%%%%%%%%%.
      *%%%%%%%%%%%%%%%%%%%%%%%%%%%
      %%%%%%%%%%%%%%%%%%%%%%%%%%%%
  %: #%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
   %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%+
    %%%%%%%%%++#%%%%%%%%%%%%%%%%%%%*
   -%:#%#%%         #%%%#%%%%%%%%%%*
   %+ @ +%+  -- :   #%%%  +%%%%%%%%   +
   *%%# .%       %  *%%#   :%%%%%%#   #*
    %%- #.       .% *%%.    %%%%%%   *%%-
   %%% :*          %%%%    .%%%%%    %%%=
  #%:  %            %%+    %%%%%     %%%
  ==  #.                 %%%%%%     +%%#
                      *%%%%%%%*     %%%+
                     %%%%%%%%%     -%%#
                    %%%%%%  *%%%%%%%%
                    %%%%-
                    %%+
                     %%
                       %%
                         +=
                      %%%#
'''

KNIGHT = r'''
    .:..
     ..-::--:-:.
         .::::-::--:::.      .:.
                .:-::--::-:..::.
                   ...  .::.:--=++=:.
                 :- .:-:  .-:=:=-:---=-:
                .:-.  :.: .-:::--::..--:
                .=::::-+-   .-:-.-:
                 --. .=-:.  .-::---.
                .==-:.::-.--:-:-=--::
              .--. .--=--::-:-:--::-
             ::-.   -:.:-.-=::+-::.
            ..:.-.  -:::=-::..
            ::...:...:..-::-
            -:   -.:.:.:-:-- ...
            -    :.: -.:..-..:..:
            -    :--+..:+.-.-:==.
           ::.  ....=-.-+=:.=:=:
           -..  -:.:..... ..:.--.
          .::. -.:..:.:-::.:.:.::.
         .-:. .-..::::.::..:..:.:-..
        .:    ..::::..:. ::.:.-::-..
      .-..    .:.:..--..  -:-::-.-:-:
    .::. ..  ::-.::.:.:. :. -.:-:::::.
  .::.  ...:-.:::::-.:. .- -.:.--:=--.
.:.. ..:. ::  .-.::..:  ...:.::-   .-.
.-. ..  .-.  ..:-.  .. .-.:...-:   :-
  :-..:=:.  .:-.   .:. ::-:   --.  .-
    ...:.-::::-::=-:...:.:......-.  :
      :--=-.           :..      :::--.
'''

ACTIONS = (
    "attack",
    "health",
    "defense"
)

MENU_ITEMS = [
    "Play",
    "Controls",
    "Credits",
    "Exit"
]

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
    "https://www.pinterest.com/pin/408279522458939213/",
    "https://www.asciiart.eu/image-to-ascii",
    "Pinterest - Knight coloring page warrior",
    "https://www.pinterest.com/pin/133208101471057424/",
    "https://www.asciiart.eu/image-to-ascii",
    "",
    "Tools used:",
    "VS Code, GitHub Desktop",
    "Claude",
    "",
    "Thanks for playing!",
    "",
]

CONTROLS = [
    "CONTROLS",
    "",
    "Press the ↑ arrow key to navigate up on a selection.",
    "",
    "Press the ↓ arrow key to navigate down on a selection.",
    "",
    "Press the ↵ enter key to execute a selection.",
    "",
    "The health potions heal for 50.",
    "",
    "The defense potions reduce attack damage by half for two turns."
]

STORY = [
    "One night, you and your wife were sitting under",
    "the bright, full moon. Then, a werewolf leaps from",
    "behind you and slaughters your wife.",
    "You must now avenge her." 
]

TYPE_SPEED = 0.05

GENERAL_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "general-music.mp3"

BOSS_MUSIC = Path(__file__).resolve().parent.parent / "Assets" / "boss-music.mp3"

PLAYER_DAMAGED = Path(__file__).resolve().parent.parent / "Assets" / "player-damaged.wav"
