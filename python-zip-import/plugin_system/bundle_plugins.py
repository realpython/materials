"""Bundle each plugin into its own ZIP file inside rp_plugins/plugins/."""

import zipfile
from pathlib import Path

plugins_dir = Path("rp_plugins/plugins/")
plugins_dir.mkdir(exist_ok=True)

plugins = ("web_message", "tk_message")

for plugin in plugins:
    with zipfile.PyZipFile(
        plugins_dir / f"{plugin}.zip", mode="w"
    ) as zip_plugin:
        zip_plugin.writepy(plugin)
