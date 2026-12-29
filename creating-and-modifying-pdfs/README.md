# Creating and Modifying PDFs With Python

This folder contains resources and materials for Real Python's [Creating and Modifying PDFs With Python](https://realpython.com/creating-modifying-pdf/) tutorial.

There are two subfolders in this folder:

1. **`practice_files/`:** Contains the sample PDFs used in the tutorial
2. **`source_code/`:** Contains source code from the tutorial

The source code files are organized by section of the tutorial, and the start of each subsection is indicated with comments.

## Setup

The code requires Python 3.11 or later. Create and activate a [virtual environment](https://realpython.com/python-virtual-environments-a-primer/), then install the pinned versions of `pypdf`, `cryptography`, and ReportLab that the tutorial uses:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The `cryptography` package is what `pypdf` uses for the AES-256 encryption in `05-encrypting-and-decrypting-pdfs.py`.

## Usage

The scripts expect the `creating-and-modifying-pdfs/` folder in your home directory, as described in the tutorial. Run each script from the folder where you want the output PDFs to appear:

```sh
(venv) $ python source_code/01-extracting-text-from-a-pdf.py
```

The content of the companion tutorial was adapted from the "Creating and Modifying PDF Files" chapter of the book [*Python Basics: A Practical Introduction to Python 3*](https://realpython.com/products/python-basics-book/). If you enjoy this tutorial, check out the full book!
