import base64

import cv2
import numpy as np

# HSV range for each color (red is at both ends of the hue scale)
colors = {
    "red": [((0, 80, 80), (10, 255, 255)), ((170, 80, 80), (179, 255, 255))],
    "green": [((40, 80, 80), (85, 255, 255))],
    "blue": [((90, 80, 80), (130, 255, 255))],
}


# Convert the canvas image into an OpenCV image with a white background
def read_image(image):
    data = base64.b64decode(image.split(",")[-1])
    drawing = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)

    alpha = drawing[:, :, 3:] / 255
    sketch = drawing[:, :, :3] * alpha + 255 * (1 - alpha)
    return sketch.astype(np.uint8)


# Find which colors are in the sketch, the most used color comes first
def find_colors(sketch):
    hsv = cv2.cvtColor(sketch, cv2.COLOR_BGR2HSV)
    found = {}

    for name, ranges in colors.items():
        pixels = 0
        for low, high in ranges:
            pixels += cv2.countNonZero(cv2.inRange(hsv, low, high))

        # ignore very small marks
        if pixels > 200:
            found[name] = pixels

    return sorted(found, key=found.get, reverse=True)
