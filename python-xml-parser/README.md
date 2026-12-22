# A Roadmap to XML Parsers in Python

Sample code and data for the [A Roadmap to XML Parsers in Python](https://realpython.com/python-xml-parser/) tutorial on Real Python.

## Setup

The code requires Python 3.11 or later. Create and activate a [virtual environment](https://realpython.com/python-virtual-environments-a-primer/), and then install the pinned dependencies:

```console
$ python -m pip install -r requirements.txt
```

## Usage

Run each script from this folder so it can find the sample SVG image:

```console
$ python dom_minidom.py
$ python sax_to_json.py
$ python sax_namespaces.py
$ python pulldom_expand.py
$ python etree_example.py
$ python etree_pull_parser.py
$ python untangle_example.py
$ python xmltodict_example.py
$ python lxml_schema.py
$ python bs4_example.py
$ python defused.py
```

The standard-library examples read `smiley.svg`, which includes a DTD with a custom entity. Recent versions of `untangle` and `xmltodict` refuse to process that DTD, and BeautifulSoup with a recent `lxml` returns an empty document for it, so the third-party examples read `smiley_no_dtd.svg` instead.

The `xml_tag_stream.py` module defines the `XMLTagStream` class for scanning a huge XML file made of repeated elements:

```pycon
>>> from xml_tag_stream import XMLTagStream
>>> with XMLTagStream("abstract.xml", "doc") as stream:
...     for doc in stream:
...         print(doc.title.cdata)
...
```

### Real-Time XML Messages

The `realtime/` folder contains the WebSocket server, its HTML client, and the XML Schema for the data-binding example:

```console
$ cd realtime/
$ python server.py
```

Then open `client.html` in your web browser, and move the mouse or press keys to send XML messages to the server.

To generate the data-binding models from the XML Schema and use them, run:

```console
$ generateDS -o models.py models.xsd
$ python parse_keyboard_event.py
```
