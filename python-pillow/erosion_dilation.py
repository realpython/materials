"""Erode and dilate a binary image."""

from PIL import Image, ImageFilter


def erode(cycles, image):
    for _ in range(cycles):
        image = image.filter(ImageFilter.MinFilter(3))
    return image


def dilate(cycles, image):
    for _ in range(cycles):
        image = image.filter(ImageFilter.MaxFilter(3))
    return image


if __name__ == "__main__":
    filename = "dot_and_hole.jpg"
    with Image.open(filename) as img:
        img.load()

    erode(3, img).show()
    dilate(3, img).show()

    # Remove the dot, then restore the hole to its original size
    eroded_img = erode(10, img)
    eroded_img.show()
    dilate(10, eroded_img).show()
