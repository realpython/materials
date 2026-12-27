"""Open, inspect, crop, resize, save, flip, and rotate an image."""

from PIL import Image

filename = "buildings.jpg"
with Image.open(filename) as img:
    img.load()

print(type(img))
print(isinstance(img, Image.Image))
img.show()

print(img.format)
print(img.size)
print(img.mode)

# Crop and resize
cropped_img = img.crop((300, 150, 700, 1000))
print(cropped_img.size)
cropped_img.show()

low_res_img = cropped_img.resize(
    (cropped_img.width // 4, cropped_img.height // 4)
)
low_res_img.show()

low_res_img = cropped_img.reduce(4)

cropped_img.save("cropped_image.jpg")
low_res_img.save("low_resolution_cropped_image.png")

# Flip and rotate
converted_img = img.transpose(Image.FLIP_TOP_BOTTOM)
converted_img.show()

rotated_img = img.rotate(45)
rotated_img.show()

rotated_img = img.rotate(45, expand=True)
rotated_img.show()
