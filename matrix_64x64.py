
import time
import math
from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image, ImageDraw

# Matrix configuration
options = RGBMatrixOptions()
options.rows = 64
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "regular"
options.disable_hardware_pulsing = True


matrix = RGBMatrix(options=options)

options.multiplexing = 0
options.row_address_type = 0

# Physics
x = 32.0
y = 20.0

vx = 22.0
vy = 12.0

radius = 3
gravity = 0.0
restitution = 1.0

last_time = time.monotonic()

try:
    while True:
        now = time.monotonic()
        dt = min(now - last_time, 0.05)
        last_time = now

        # Apply gravity
        vy += gravity * dt

        # Update position
        x += vx * dt
        y += vy * dt

        # Bounce off left and right walls
        if x - radius < 0:
            x = radius
            vx = abs(vx) * restitution

        elif x + radius >= 64:
            x = 63 - radius
            vx = -abs(vx) * restitution

        # Bounce off top and bottom walls
        if y - radius < 0:
            y = radius
            vy = abs(vy) * restitution

        elif y + radius >= 64:
            y = 63 - radius
            vy = -abs(vy) * restitution

        # Create 64x64 image
        image = Image.new("RGB", (64, 64), (0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Draw ball
        draw.ellipse(
            (
                int(x - radius),
                int(y - radius),
                int(x + radius),
                int(y + radius)
            ),
            fill=(255, 255, 255)
        )

        # Display image
        matrix.SetImage(image)

        time.sleep(0.01)

except KeyboardInterrupt:
    pass

finally:
    matrix.Clear()