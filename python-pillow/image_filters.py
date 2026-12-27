"""Blur, sharpen, smooth, and emboss an image, and detect its edges."""

from PIL import Image, ImageFilter

filename = "buildings.jpg"
with Image.open(filename) as img:
    img.load()

# Blurring, sharpening, and smoothing
blur_img = img.filter(ImageFilter.BLUR)
blur_img.show()

img.crop((300, 300, 500, 500)).show()
blur_img.crop((300, 300, 500, 500)).show()

img.filter(ImageFilter.BoxBlur(5)).show()
img.filter(ImageFilter.BoxBlur(20)).show()
img.filter(ImageFilter.GaussianBlur(20)).show()

sharp_img = img.filter(ImageFilter.SHARPEN)
img.crop((300, 300, 500, 500)).show()
sharp_img.crop((300, 300, 500, 500)).show()

smooth_img = img.filter(ImageFilter.SMOOTH)
img.crop((300, 300, 500, 500)).show()
smooth_img.crop((300, 300, 500, 500)).show()

# Edge detection, edge enhancement, and embossing
img_gray = img.convert("L")
edges = img_gray.filter(ImageFilter.FIND_EDGES)
edges.show()

img_gray_smooth = img_gray.filter(ImageFilter.SMOOTH)
edges_smooth = img_gray_smooth.filter(ImageFilter.FIND_EDGES)
edges_smooth.show()

edge_enhance = img_gray_smooth.filter(ImageFilter.EDGE_ENHANCE)
edge_enhance.show()

emboss = img_gray_smooth.filter(ImageFilter.EMBOSS)
emboss.show()
