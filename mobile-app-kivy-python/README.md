# Build a Mobile Application With the Kivy Python Framework

This folder provides the code examples for the Real Python tutorial [Build a Mobile Application With the Kivy Python Framework](https://realpython.com/mobile-app-kivy-python/).

## Folder Content

- `examples/` contains the short examples from the tutorial:
    - `hello.py` shows a "Hello from Kivy" label.
    - `image.py` displays an image. Replace `/path/to/real_python.png` with the path to an image on your computer.
    - `boxlayout.py` arranges five randomly colored buttons in a `BoxLayout`.
    - `button_event.py` binds a button's `on_press` event to a method.
    - `button.py` and `button.kv` build the same button with the KV language. Keep both files in the same folder.
- `kvcalc/main.py` is the complete calculator app that you package in the tutorial.

## Setup

Kivy 2.3.2 supports Python 3.8 to 3.14. Create and activate a virtual environment with one of those Python versions, then install the requirements:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

On Windows, activate the environment with `venv\Scripts\activate` instead.

The packaging tools for the mobile platforms have their own requirements, so install them only when you need them:

- **Android:** `python -m pip install buildozer==1.6.0` (Linux or macOS, or WSL on Windows)
- **iOS:** `python -m pip install Cython==3.0.11 kivy-ios` (macOS with Xcode)

## Usage

Run any example from its folder:

```console
(venv) $ cd examples
(venv) $ python hello.py
```

Run the calculator:

```console
(venv) $ cd kvcalc
(venv) $ python main.py
```

To package the calculator as a desktop executable, run PyInstaller from the `kvcalc/` folder:

```console
(venv) $ pyinstaller main.py -w --onefile
```

See the tutorial for packaging the app for Android with Buildozer and for iOS with `kivy-ios`.
