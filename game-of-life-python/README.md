# `rplife`

Conway's Game of Life in your terminal, to accompany the Real Python tutorial [Build Conway's Game of Life With Python](https://realpython.com/conway-game-of-life-python/).

## Installation

1. Create and activate a Python virtual environment:

```sh
$ python -m venv ./venv
$ source venv/bin/activate
(venv) $
```

2. Install `rplife` in editable mode:

```sh
(venv) $ cd source_code_final
(venv) $ python -m pip install -e .
```

On Windows, this command also installs [`windows-curses`](https://pypi.org/project/windows-curses/) because Python for Windows doesn't include the `curses` module. Its current release, 2.4.2, supports Python 3.6 to 3.14.

## Execution

To execute `rplife`, go ahead and run the following command:

```sh
(venv) $ rplife -a
```

## Author

Real Python - Email: office@realpython.com

## License

Distributed under the MIT license. See `LICENSE` for more information.
