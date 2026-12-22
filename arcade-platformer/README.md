# Build a Platform Game in Python With Arcade

This folder contains the code, tile maps, images, and sounds for the Real Python tutorial [Build a Platform Game in Python With Arcade](https://realpython.com/platformer-python-arcade/).

## Setup

The game needs Python 3.10 or later and the `arcade` library. Create a virtual environment and install the pinned dependencies:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Windows, activate the environment with `venv\Scripts\activate` instead.

On Python 3.14 and later, some of `arcade`'s dependencies don't ship prebuilt packages yet, so `pip` compiles them from source and needs a C compiler. If the install fails there, use Python 3.13.

## Usage

Run the finished game from the root of this folder:

```console
(venv) $ python arcade_platformer/arcade_platformer.py
```

Press Enter on the title screen to start, I to see the instructions, and Esc to pause.

The files `arcade_platformer/01_game_skeleton.py` through `arcade_platformer/15_moving_platforms.py` contain the game at each stage of the tutorial. Each one runs on its own in the same way:

```console
(venv) $ python arcade_platformer/06_keyboard_movement.py
```

The tile maps in `assets/` were created with [Tiled](https://www.mapeditor.org/) and the tileset `assets/arcade_platformer.tsx`.

## Credits

All game artwork is from [Kenney.nl](https://kenney.nl/). Game sounds and tile maps are by the author.
