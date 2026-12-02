
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# =================================
# MATRIX AI 64
# =================================

WIDTH = 64
HEIGHT = 64
SCALE = 8

FOLDER = "obrazky"

os.makedirs(FOLDER, exist_ok=True)

# =================================
# OKNO SIMULÁTORU
# =================================

root = tk.Tk()
root.title("MATRIX AI 64")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=WIDTH * SCALE,
    height=HEIGHT * SCALE,
    bg="black",
    highlightthickness=0
)
canvas.pack(padx=10, pady=10)

image_label = tk.Label(root, text="Žádný obrázek")
image_label.pack()

# =================================
# PŘEVOD OBRÁZKU NA 64x64
# =================================

def convert_image(path):

    img = Image.open(path).convert("RGB")

    # Zachování poměru stran
    img.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)

    # Černé pozadí
    result = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))

    x = (WIDTH - img.width) // 2
    y = (HEIGHT - img.height) // 2

    result.paste(img, (x, y))

    return result


# =================================
# ZOBRAZENÍ NA MATRIX
# =================================

current_photo = None

def show_image(img):

    global current_photo

    enlarged = img.resize(
        (WIDTH * SCALE, HEIGHT * SCALE),
        Image.Resampling.NEAREST
    )

    current_photo = ImageTk.PhotoImage(enlarged)

    canvas.delete("all")
    canvas.create_image(
        0, 0,
        anchor="nw",
        image=current_photo
    )


# =================================
# NAČTENÍ OBRÁZKŮ ZE SLOŽKY
# =================================

files = []

def refresh_images():

    global files

    extensions = (".png", ".jpg", ".jpeg", ".bmp", ".webp")

    files = [
        f for f in os.listdir(FOLDER)
        if f.lower().endswith(extensions)
    ]

    files.sort()

    image_list.delete(0, tk.END)

    for file in files:
        image_list.insert(tk.END, file)


# =================================
# VÝBĚR A ZOBRAZENÍ OBRÁZKU
# =================================

def select_image(event=None):

    selection = image_list.curselection()

    if not selection:
        return

    filename = files[selection[0]]
    path = os.path.join(FOLDER, filename)

    try:
        img = convert_image(path)
        show_image(img)

        image_label.config(
            text=f"{filename} | 64 × 64 px"
        )

    except Exception as e:
        messagebox.showerror(
            "Chyba obrázku",
            str(e)
        )


# =================================
# ROZHRANÍ
# =================================

tk.Label(
    root,
    text="MATRIX AI 64 – GALERIE OBRÁZKŮ",
    font=("Arial", 14, "bold")
).pack(pady=5)

image_list = tk.Listbox(
    root,
    width=45,
    height=8
)
image_list.pack(padx=10, pady=5)

image_list.bind(
    "<<ListboxSelect>>",
    select_image
)

tk.Button(
    root,
    text="Obnovit seznam obrázků",
    command=refresh_images
).pack(pady=5)

refresh_images()

root.mainloop()
