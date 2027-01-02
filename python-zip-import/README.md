# Python Zip Imports: Distribute Modules and Packages Quickly

This folder contains the sample code for the Real Python tutorial [Python Zip Imports: Distribute Modules and Packages Quickly](https://realpython.com/python-zip-import/).

## Setup

The code was tested with Python 3.15 and needs Python 3.10 or later. It only uses the standard library, so there's nothing to install. The `tk_message` plugin needs Tkinter, which some Linux distributions package separately. For example, on Ubuntu, you can run `sudo apt install python3-tk`.

## Usage

The ZIP files aren't included because they hold bytecode that only works with the Python version that compiled it. Create them first, and use the same Python version for all the commands.

### Bundle Modules and Packages

Create `hello.zip` and `hello_pkg.zip`:

```console
$ cd bundle_zips/
$ python bundle_module.py
$ python bundle_package.py
```

### Import Code From the ZIP Files

Once you've created the ZIP files, run the import examples from the `import_zips/` folder:

```console
$ cd ../import_zips/
$ python insert_module.py
$ python insert_package.py
$ python append_module.py
$ python use_zipimporter.py
```

### Run the Plugin System

Bundle the two plugins into `rp_plugins/plugins/`, and then run `main.py` from inside `rp_plugins/`:

```console
$ cd ../plugin_system/
$ python bundle_plugins.py
$ cd rp_plugins/
$ python main.py
```

The script shows a Tkinter message box and opens a page in your web browser.
