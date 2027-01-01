# Traditional Face Detection With Python

This folder contains the sample code for the Real Python tutorial [Traditional Face Detection With Python](https://realpython.com/traditional-face-detection-python/).

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Make sure you install `opencv-contrib-python` and not `opencv-python`. Starting with OpenCV 5, `CascadeClassifier` lives in the contrib `xobjdetect` module.

## Usage

Pass the path to an image that contains faces:

```sh
(venv) $ python detect_faces.py path/to/your-image.jpg
```

The script draws a green rectangle around each detected face and shows the result in a window. Press any key to close it.

On a machine without a graphical display, pass a second path to save the result to a file instead:

```sh
(venv) $ python detect_faces.py path/to/your-image.jpg detected-faces.jpg
```
