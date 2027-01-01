import zipapp

zipapp.create_archive(
    source="realpython/",
    target="realpython.pyz",
    interpreter="/usr/bin/env python3",
)
