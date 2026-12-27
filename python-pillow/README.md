# Image Processing With the Python Pillow Library

This folder accompanies the Real Python tutorial [Image Processing With the Python Pillow Library](https://realpython.com/image-processing-with-the-python-pillow-library/). It contains the code from the tutorial and the images you'll need while exploring it.

## Setup

You need Python 3.12 or later. Create and activate a virtual environment, then install the dependencies:

```console
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

## Usage

Run the scripts from inside this folder so that they can find the images:

```console
(venv) $ python basic_operations.py
```

| Script | What it does |
| --- | --- |
| `basic_operations.py` | Opens, crops, resizes, saves, flips, and rotates an image |
| `bands_and_modes.py` | Converts between modes, then splits and merges bands |
| `tile.py` | Defines `tile()`, which shows several images side by side |
| `image_filters.py` | Blurs, sharpens, smooths, and embosses an image, and finds its edges |
| `erosion_dilation.py` | Defines `erode()` and `dilate()` and tries them on `dot_and_hole.jpg` |
| `cat_monastery.py` | Segments the cat, pastes it into the courtyard, and adds a watermark |
| `spot_the_difference.py` | Subtracts one image from another with NumPy |
| `create_images.py` | Creates grayscale and color images from NumPy arrays |
| `create_animation.py` | Saves a GIF animation to `animation.gif` |

Most scripts call `.show()`, which opens each image in your default image viewer, so expect several windows.

## Image Credits

- [`buildings.jpg`](buildings.jpg): [Pixabay](https://pixabay.com/photos/buildings-amsterdam-historic-6778915/) by [memorycatcher](https://pixabay.com/users/memorycatcher-168384/)
- [`cat.jpg`](cat.jpg): [Pixabay](https://pixabay.com/photos/cat-pet-feline-animal-fur-3591348/) by [mabelamber](https://pixabay.com/users/mabelamber-1377835/)
- [`house_left.jpg`](house_left.jpg): [Pixabay](https://pixabay.com/vectors/house-houses-spot-the-difference-3208132/) by [creozavr](https://pixabay.com/users/creozavr-2567670/)
- [`house_right.jpg`](house_right.jpg): [Pixabay](https://pixabay.com/vectors/house-houses-spot-the-difference-3208132/) by [creozavr](https://pixabay.com/users/creozavr-2567670/)
- [`monastery.jpg`](monastery.jpg): [Pixabay](https://pixabay.com/photos/monastery-vault-cloister-columns-6560623/) by [tama66](https://pixabay.com/users/tama66-1032521/)
- [`strawberry.jpg`](strawberry.jpg): [Pixabay](https://pixabay.com/photos/strawberry-fruit-food-fresh-6648685/) by [geoluro11](https://pixabay.com/users/geoluro11-15863448/)
