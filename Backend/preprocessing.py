import base64

import cv2
import numpy as np

# HSV range for each color (red is at both ends of the hue scale)
colors = {
    "red": [((0, 80, 80), (7, 255, 255)), ((170, 80, 80), (179, 255, 255))],
    "orange": [((9, 80, 80), (18, 255, 255))],
    "yellow": [((20, 80, 80), (35, 255, 255))],
    "green": [((40, 80, 80), (85, 255, 255))],
    "blue": [((90, 80, 80), (125, 255, 255))],
    "purple": [((130, 80, 80), (160, 255, 255))],
}


# Convert the canvas image into an OpenCV image with a white background
def read_image(image):
    data = base64.b64decode(image.split(",")[-1])
    drawing = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)

    alpha = drawing[:, :, 3:] / 255
    sketch = drawing[:, :, :3] * alpha + 255 * (1 - alpha)
    return sketch.astype(np.uint8)


# Find which colors are in the sketch and how many shapes each color has
def find_colors(sketch):
    hsv = cv2.cvtColor(sketch, cv2.COLOR_BGR2HSV)
    found = {}

    for name, ranges in colors.items():
        mask = np.zeros(hsv.shape[:2], np.uint8)
        for low, high in ranges:
            mask += cv2.inRange(hsv, low, high)

        # remove tiny marks, then join lines that are close to each other
        mask = cv2.erode(mask, np.ones((7, 7), np.uint8))
        mask = cv2.dilate(mask, np.ones((31, 31), np.uint8))

        shapes = cv2.connectedComponents(mask)[0] - 1
        if shapes > 0:
            found[name] = shapes

    return found


# White lines on black, this is what the sketch model reads
def find_lines(sketch):
    saturation = cv2.cvtColor(sketch, cv2.COLOR_BGR2HSV)[:, :, 1]
    lines = cv2.inRange(saturation, 80, 255)
    return cv2.resize(lines, (768, 512))
