import pathlib

# Path has no .read_toml() method, so this line raises an AttributeError
settings = pathlib.Path("config.toml").read_toml()
