# The Beginner's Guide to Python Turtle

This folder provides the code examples for the Real Python tutorial [The Beginner's Guide to Python Turtle](https://realpython.com/beginners-guide-python-turtle/).

In the tutorial, you type each command into the Python REPL and watch the turtle respond. The scripts in this folder collect the same commands, one script per section, so that you can run them from a file instead.

## Setup

You need Python 3.12 or later. The `turtle` module is part of Python's standard library, so there are no packages to install.

## Usage

Run any script with Python:

```sh
$ python drawing_shapes.py
```

Each script opens the turtle screen, draws, and then calls `turtle.done()` so that the window stays open. Close the window to end the script.

| Script | Tutorial section |
| --- | --- |
| `drawing_shapes.py` | Moving the turtle and drawing a square, a circle, and a dot |
| `customizing_turtle.py` | Changing the screen, the turtle, and the pen |
| `pen_up_and_down.py` | Picking the pen up and down |
| `stamps_and_clones.py` | Leaving a stamp and cloning your turtle |
| `loops_and_conditionals.py` | `for` loops, `while` loops, and conditional statements |
| `turtle_race.py` | Final project: the Python turtle race |

The `loops_and_conditionals.py` and `turtle_race.py` scripts ask for input in the terminal, so keep the terminal and the turtle window side by side.

## Author

- **Nikita Silaparasetty**

## License

Distributed under the MIT license. See `LICENSE` in the root directory of this `materials` repo for more information.
