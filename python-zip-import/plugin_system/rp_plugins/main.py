import importlib.util
import zipimport
from pathlib import Path


def load_plugins(path):
    plugins = []
    for zip_plugin in path.glob("*.zip"):
        importer = zipimport.zipimporter(str(zip_plugin))
        spec = importer.find_spec("plugin")
        plugin_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(plugin_module)
        plugins.append(getattr(plugin_module, "main"))
    return plugins


if __name__ == "__main__":
    path = Path("plugins/")
    plugins = load_plugins(path)
    for plugin in plugins:
        plugin("Hello, World!", "Greeting!")
