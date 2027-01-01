"""Configure pandas display options at interpreter startup.

Point the PYTHONSTARTUP environment variable at this file, and every
interactive session starts with pandas imported and these options set.
"""

import pandas as pd


def start():
    options = {
        "display": {
            "max_columns": None,
            "max_colwidth": 25,
            "expand_frame_repr": False,  # Don't wrap to multiple pages
            "max_rows": 14,
            "min_rows": 14,
            "max_seq_items": 50,  # Max length of printed sequence
            "precision": 4,
            "show_dimensions": False,
        },
    }

    for category, option in options.items():
        for op, value in option.items():
            pd.set_option(f"{category}.{op}", value)


if __name__ == "__main__":
    start()
    del start  # Clean up namespace in the interpreter
