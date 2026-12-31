# PySimpleGUI: The Simple Way to Create a GUI With Python

This folder provides the code examples for the Real Python tutorial [PySimpleGUI: The Simple Way to Create a GUI With Python](https://realpython.com/pysimplegui-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script is a complete example from the tutorial. Run them from your terminal:

```console
(venv) $ python hello_world.py
(venv) $ python hello_psg.py
(venv) $ python img_viewer.py
(venv) $ python psg_matplotlib.py
(venv) $ python psg_opencv.py
```

- `hello_world.py` opens an empty window.
- `hello_psg.py` shows a text element and an OK button inside an event loop.
- `img_viewer.py` lets you browse a folder and view its PNG and GIF images.
- `psg_matplotlib.py` embeds a Matplotlib figure in a PySimpleGUI window.
- `psg_opencv.py` applies OpenCV filters to your webcam stream in real time. It needs a camera.

To package the image viewer as an executable, run `pyinstaller img_viewer.py` and look in the `dist/` folder.
