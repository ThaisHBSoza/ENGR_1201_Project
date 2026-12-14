## About

Project is a game simulation that is played in the Windows OS terminal. The story is the following:
<br>
<br>
"One night, you and your wife were sitting under<br>
the bright, full moon. Then, a werewolf leaps from<br>
behind you and slaughters your wife.<br>
You must now avenge her."

## Setup

To run our project, ensure to install the latest version of [python](https://www.python.org/downloads/).
Next, run the following commands at the root directory of this project folder:

1) `pip install -r requirements.txt`

2) `python main.py`

## Hierarchical Project Structure

```
ENGR_1201_Project/
│
├── main.py
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
│
├── Assets/
│   ├── general-music.mp3
│   ├── boss-music.mp3
|   └── player-damaged.wav
│
├── Docs/
│   ├── story-outline.png
│   ├── project-outline.txt
│   └── Project Proposal.docx
│
├── Scenes/
│   ├── __init__.py
│   ├── menu.py
│   ├── play.py
│   ├── battle_scene.py
│   ├── controls.py
│   ├── credits.py
│   └── exit.py
│
├── Scripts/
│   ├── __init__.py
│   ├── player.py
│   ├── boss.py
│   ├── items.py
│   └── battle_system.py
│
└── Utils/
    ├── __init__.py
    ├── consts.py
    ├── exit_control.py
    ├── fetch_music.py
    ├── fetch_sfx.py
    └── screen_helper.py
```
