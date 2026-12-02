
from rgbmatrix import RGBMatrix, RGBMatrixOptions
from PIL import Image, ImageDraw

# Nastavení LED matice
options = RGBMatrixOptions()
options.rows = 64
options.cols = 64
options.chain_length = 1
options.parallel = 1
options.hardware_mapping = "regular"
options.brightness = 70

# Připojení matice
matrix = RGBMatrix(options=options)

# Vytvoření obrázku 64x64
image = Image.new("RGB", (64, 64), (0, 0, 0))
draw = ImageDraw.Draw(image)

# Nakreslení fialového kolečka
draw.ellipse(
    (16, 16, 48, 48),
    fill=(160, 0, 255)
)

# Zobrazení na LED panelu
matrix.SetImage(image)

print("MATRIX AI 64 - TEST")
print("Fialové kolečko je zobrazeno.")
print("Ukončení: CTRL+C")

try:
    while True:
        pass

except KeyboardInterrupt:
    matrix.Clear()
    print("Panel vypnut.")
