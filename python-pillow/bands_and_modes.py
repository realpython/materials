"""Convert an image between modes, then split and merge its bands."""

from PIL import Image

from tile import tile

filename = "strawberry.jpg"
with Image.open(filename) as img:
    img.load()

cmyk_img = img.convert("CMYK")
gray_img = img.convert("L")  # Grayscale

cmyk_img.show()
gray_img.show()

print(img.getbands())
print(cmyk_img.getbands())
print(gray_img.getbands())

red, green, blue = img.split()
print(red)
print(red.mode)

zeroed_band = red.point(lambda _: 0)

red_merge = Image.merge("RGB", (red, zeroed_band, zeroed_band))
green_merge = Image.merge("RGB", (zeroed_band, green, zeroed_band))
blue_merge = Image.merge("RGB", (zeroed_band, zeroed_band, blue))

red_merge.show()
green_merge.show()
blue_merge.show()

strawberry_channels = tile(red_merge, green_merge, blue_merge)
strawberry_channels.show()
