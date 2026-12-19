# Python's ChainMap: Manage Multiple Contexts Effectively

This folder provides the code examples for the Real Python tutorial [Python's ChainMap: Manage Multiple Contexts Effectively](https://realpython.com/python-chainmap/).

## Setup

The code requires Python 3.6 or later. The examples only use the standard library, so there's nothing to install.

## Usage

Each script mirrors one section of the tutorial and prints the results you see in the article:

```sh
$ python instantiating.py
$ python dict_operations.py
$ python merging.py
$ python additional_features.py
$ python scopes.py
$ python templates.py
$ python inventories.py
$ python proxy_config.py
$ python crm_user.py
```

- `instantiating.py` creates `ChainMap` objects from dictionaries, other mappings, and `.fromkeys()`.
- `dict_operations.py` looks up, iterates over, and mutates keys in a chain map.
- `merging.py` compares chaining dictionaries with merging them using `.update()`.
- `additional_features.py` uses `.maps`, `.new_child()`, and `.parents`.
- `scopes.py` emulates how Python looks up names across namespaces.
- `templates.py` shows how `string.Template` uses `ChainMap` to prioritize keyword arguments.
- `inventories.py` accesses two price inventories as one.
- `proxy_config.py` prioritizes the settings of a command-line app.
- `crm_user.py` provides default argument values to a base class's initializer. It adds a small `CRMComponent` class, which the tutorial leaves out, so the example runs on its own.

Starting with Python 3.12, an `OrderedDict` prints with dictionary formatting, such as `OrderedDict({'one': 1, 'two': 2})`. The tutorial also breaks long `ChainMap` reprs across several lines for readability, while Python prints them on a single line.
