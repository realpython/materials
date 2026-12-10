# How to Work With a PDF in Python

This folder contains the code examples for the Real Python tutorial [How to Work With a PDF in Python](https://realpython.com/pdf-python/).

The scripts use [`pypdf`](https://pypdf.readthedocs.io/en/stable/) to read metadata, rotate, merge, split, watermark, and encrypt PDF files.

## Files

| File | Description |
|------|-------------|
| `extract_doc_info.py` | Print a PDF's metadata and page count |
| `rotate_pages.py` | Rotate pages clockwise and counterclockwise |
| `pdf_merging.py` | Merge several PDFs into one file |
| `pdf_splitting.py` | Split a PDF into one file per page |
| `pdf_watermarker.py` | Stamp a watermark onto every page |
| `pdf_encrypt.py` | Password-protect a PDF with AES-256 |
| `document1.pdf`, `document2.pdf` | Small sample inputs for `pdf_merging.py` |
| `watermark.pdf` | Sample watermark for `pdf_watermarker.py` |
| `requirements.txt` | Pinned dependencies for this folder |

## Setup

You need Python 3.10 or later. Create and activate a [virtual environment](https://realpython.com/python-virtual-environments-a-primer/), then install the dependencies:

```shell
$ python3 -m venv .venv/
$ source .venv/bin/activate
(.venv) $ python -m pip install -r requirements.txt
```

The `cryptography` package is what `pypdf` uses for AES encryption in `pdf_encrypt.py`.

## Usage

Some scripts expect PDFs that you add to this folder yourself, as described in the tutorial:

- `reportlab-sample.pdf`: the free sample of [ReportLab: PDF Processing with Python](https://leanpub.com/reportlab) from Leanpub, used by `extract_doc_info.py` and `pdf_encrypt.py`.
- `Jupyter_Notebook_An_Introduction.pdf`: any multi-page PDF, such as a Real Python article printed to PDF, used by `rotate_pages.py`, `pdf_splitting.py`, and `pdf_watermarker.py`.

Then run each script from this folder:

```shell
(.venv) $ python extract_doc_info.py
(.venv) $ python rotate_pages.py
(.venv) $ python pdf_merging.py
(.venv) $ python pdf_splitting.py
(.venv) $ python pdf_watermarker.py
(.venv) $ python pdf_encrypt.py
```

The scripts write their results, such as `merged.pdf` and `reportlab-encrypted.pdf`, to the current directory.
