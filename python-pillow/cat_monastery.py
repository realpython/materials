"""Segment a cat, paste it into a courtyard, and add a watermark."""

from PIL import Image, ImageFilter

from erosion_dilation import dilate, erode

# Image thresholding
filename_cat = "cat.jpg"
with Image.open(filename_cat) as img_cat:
    img_cat.load()

img_cat = img_cat.crop((800, 0, 1650, 1281))
img_cat.show()

img_cat_gray = img_cat.convert("L")
img_cat_gray.show()
threshold = 100
img_cat_threshold = img_cat_gray.point(lambda x: 255 if x > threshold else 0)
img_cat_threshold.show()

red, green, blue = img_cat.split()
red.show()
green.show()
blue.show()

threshold = 57
img_cat_threshold = blue.point(lambda x: 255 if x > threshold else 0)
img_cat_threshold = img_cat_threshold.convert("1")
img_cat_threshold.show()

# Image segmentation using thresholding
step_1 = erode(12, img_cat_threshold)
step_1.show()

step_2 = dilate(58, step_1)
step_2.show()

cat_mask = erode(45, step_2)
cat_mask.show()

cat_mask = cat_mask.convert("L")
cat_mask = cat_mask.filter(ImageFilter.BoxBlur(20))
cat_mask.show()

blank = img_cat.point(lambda _: 0)
cat_segmented = Image.composite(img_cat, blank, cat_mask)
cat_segmented.show()

# Superimposition of images using Image.paste()
filename_monastery = "monastery.jpg"
with Image.open(filename_monastery) as img_monastery:
    img_monastery.load()

img_monastery.paste(
    img_cat.resize((img_cat.width // 5, img_cat.height // 5)),
    (1300, 750),
    cat_mask.resize((cat_mask.width // 5, cat_mask.height // 5)),
)
img_monastery.show()

# Creation of a watermark
logo = "realpython-logo.png"
with Image.open(logo) as img_logo:
    img_logo.load()

img_logo.show()

img_logo = img_logo.convert("L")
threshold = 50
img_logo = img_logo.point(lambda x: 255 if x > threshold else 0)
img_logo = img_logo.resize((img_logo.width // 2, img_logo.height // 2))
img_logo = img_logo.filter(ImageFilter.CONTOUR)
img_logo.show()

img_logo = img_logo.point(lambda x: 0 if x == 255 else 255)
img_logo.show()

img_monastery.paste(img_logo, (480, 160), img_logo)
img_monastery.show()
