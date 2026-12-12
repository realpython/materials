# zen_sort_stderr.py
import sys

print("DEBUG >>> About to print the Zen of Python", file=sys.stderr)
import this  # noqa: E402, F401

print("DEBUG >>> Done printing the Zen of Python", file=sys.stderr)
