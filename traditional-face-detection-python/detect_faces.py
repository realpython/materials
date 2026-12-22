"""Detect faces in an image with OpenCV's Viola-Jones classifier.

Usage:
    python detect_faces.py path/to/your-image.jpg
    python detect_faces.py path/to/your-image.jpg detected-faces.jpg

Pass a second path to save the result instead of opening a window,
for example on a machine without a graphical display.
"""

import sys

import cv2 as cv

if len(sys.argv) < 2:
    sys.exit(__doc__)

# Read image from your local file system
original_image = cv.imread(sys.argv[1])
if original_image is None:
    sys.exit(f"Couldn't read the image {sys.argv[1]!r}")

# Convert color image to grayscale for Viola-Jones
grayscale_image = cv.cvtColor(original_image, cv.COLOR_BGR2GRAY)

# Load the classifier and create a cascade object for face detection
classifier_path = cv.data.haarcascades + "haarcascade_frontalface_alt.xml"
face_cascade = cv.CascadeClassifier(classifier_path)
if face_cascade.empty():
    sys.exit(f"Couldn't load the classifier from {classifier_path!r}")

detected_faces = face_cascade.detectMultiScale(grayscale_image)
print(f"Detected {len(detected_faces)} face(s)")

for column, row, width, height in detected_faces:
    cv.rectangle(
        original_image,
        (column, row),
        (column + width, row + height),
        (0, 255, 0),
        2,
    )

if len(sys.argv) > 2:
    cv.imwrite(sys.argv[2], original_image)
    print(f"Saved the result to {sys.argv[2]}")
else:
    cv.imshow("Image", original_image)
    cv.waitKey(0)
    cv.destroyAllWindows()
