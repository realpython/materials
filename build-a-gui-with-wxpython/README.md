# How to Build a Python GUI Application With wxPython

This folder provides the code for the MP3 tag editor that you build in the Real Python tutorial [How to Build a Python GUI Application With wxPython](https://realpython.com/python-gui-with-wxpython/).

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Linux, wxPython also needs a few desktop libraries. See the tutorial for details.

## Usage

Start the MP3 tag editor from your terminal:

```console
(venv) $ python mp3_tag_editor.py
```

Then choose *File* → *Open Folder* and select a folder that contains tagged MP3 files. Select a file in the list and click *Edit* to change its artist, album, and title.
