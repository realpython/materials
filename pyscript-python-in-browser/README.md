# A First Look at PyScript: Python in the Web Browser

This folder contains the sample code for the Real Python tutorial [A First Look at PyScript: Python in the Web Browser](https://realpython.com/pyscript-python-in-browser/).

The examples load PyScript 2022.05.1 from the PyScript website. That release runs Python 3.10.2 on Pyodide 0.20.0. Newer PyScript releases removed some of the elements used here, such as `<py-env>`, so keep the pinned URLs.

## Setup

You don't need to install any Python packages because PyScript downloads them into your browser. You need an internet connection and a local web server, since browsers block some of the examples when you open them as local files:

```console
$ python -m http.server
```

## Usage

Visit <http://localhost:8000/> and pick an example:

| File | What it shows |
| --- | --- |
| `hello_world.html` | A minimal PyScript page |
| `versions.html` | The Pyodide and Python versions in your browser |
| `sine_wave.html` | A Matplotlib plot with dependencies listed in `<py-env>` |
| `sine_wave_micropip.html` | The same plot with dependencies installed by micropip |
| `custom_module.html` | Importing your own module, `src/waves.py` |
| `loading_data.html` | Reading a CSV file and an SQLite database from `data/` |
| `repl.html` | Notebook-like cells with `<py-repl>` |
| `playground.html` | A REPL with separate output and error panels |
| `shopping_list_repl.html` | A page for trying out the `Element` class and the DOM API |
| `shopping_list.html` | The interactive shopping list with an event listener |
| `cookies.html` | Reading and writing cookies |
| `login.html` | An HTTP POST request with `pyfetch()` |
| `download_image.html` | Downloading an image to the virtual file system |
| `open_url.html` | Synchronous requests with `open_url()` |
| `local_storage.html` | Remembering the user's name in local storage |
| `gravity_sensor.html` | Detecting the orientation of a mobile device over HTTPS |
| `timeout.html` | A delayed reminder with `setTimeout()` |
| `interval.html` | A repeated callback with `setInterval()` |
| `sine-wave-interference/` | The final project, which combines NumPy and Chart.js |
