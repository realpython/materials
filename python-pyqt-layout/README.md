# PyQt Layouts: Create Professional-Looking GUI Applications

This folder provides the code examples for the Real Python tutorial [PyQt Layouts: Create Professional-Looking GUI Applications](https://realpython.com/python-pyqt-layout/).

## Setup

You need Python 3.8 or later. Create and activate a virtual environment, then install the pinned dependencies:

```console
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Each script is a standalone PyQt5 application:

- `h_layout.py`: arranges buttons horizontally with `QHBoxLayout`
- `v_layout.py`: arranges buttons vertically with `QVBoxLayout`
- `v_layout_stretch.py`: the vertical layout with a stretchable spacer at the bottom
- `g_layout.py`: places buttons in a grid with `QGridLayout`
- `g_layout_span.py`: a grid layout with a button that spans two columns
- `f_layout.py`: builds a form with `QFormLayout`
- `f_layout_spacing.py`: the form layout with extra vertical spacing between rows
- `nested_layouts.py`: nests a form layout and a vertical layout inside an outer layout
- `stacked_layout.py`: switches between pages with `QStackedLayout` and a combo box
- `tab_widget.py`: organizes options in tabs with `QTabWidget`
- `dialog.py`: sets a top-level layout on a `QDialog`

Run any of them from your terminal:

```console
(venv) $ python h_layout.py
```
