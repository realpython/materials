"""Compare how tomli_w and tomlkit preserve style in a round trip."""

import tomli
import tomli_w
import tomlkit

toml_data = """
[nested]  # Not necessary

    [nested.table]
    string       = "Hello, TOML!"
    weird_string = '''Literal
        Multiline'''
"""

print("# tomli and tomli_w")
print(tomli_w.dumps(tomli.loads(toml_data)))

print("# tomlkit")
print(tomlkit.dumps(tomlkit.loads(toml_data)))

print(tomlkit.dumps(tomlkit.loads(toml_data)) == toml_data)
