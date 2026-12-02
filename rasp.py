

from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image, ImageDraw, ImageFont
import time
import math

# Matrix configuration
options = RGBMatrixOptions()
options.rows = 64
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "regular"
options.disable_hardware_pulsing = True

matrix = RGBMatrix(options=options)



# Create image
image = Image.new("RGB", (64, 64))
draw = ImageDraw.Draw(image)

# Animation
x = 0
direction = 1

try:
    while True:
        # Clear screen
        draw.rectangle((0, 0, 63, 63), fill=(0, 0, 0))

        # Moving circle
        draw.ellipse(
            (x, 25, x + 12, 37),
            fill=(0, 255, 0)
        )

        # Draw border
        draw.rectangle(
            (0, 0, 63, 63),
            outline=(0, 0, 255)
        )

        # Display image
        matrix.SetImage(image)

        # Move circle
        x += direction * 2

        if x >= 50:
            direction = -1
        elif x <= 0:
            direction = 1

        time.sleep(0.03)

except KeyboardInterrupt:
    matrix.Clear()
