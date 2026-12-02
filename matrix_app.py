
import os
import sys
import time
import math
import json
import queue
import threading
import urllib.request
import urllib.error

# ============================================================
# MATRIX AI 64 - CONFIGURATION
# ============================================================

WIDTH = 64
HEIGHT = 64

SIMULATE = True

# AI PROVIDER
# Pouziva OpenAI-compatible Chat Completions API.

AI_PROVIDER = "custom"

# Sem vloz skutecnou adresu API vcetne endpointu.
# Priklad formatu: https://server.example/v1/chat/completions
AI_URL = "https://TVUJ-SERVER/v1/chat/completions"

# Skutecny nazev modelu od poskytovatele.
AI_MODEL = "NAZEV-MODELU"

# Klic se nacita z promenne prostredi Windows.
AI_KEY = os.environ.get("MATRIX_AI_KEY", "")

AI_TIMEOUT = 45

SYSTEM_PROMPT = """
Jsi MATRIX AI, osobni AI asistent na 64x64 LED displeji.
Odpovidej cesky, pratelsky a strucne.
Tve odpovedi se zobrazuji jako bezici text.
"""

# Pocet poslednich konverzacnich zpráv uchovavanych v kontextu.
MAX_HISTORY = 12


# ============================================================
# AUTOMATIC INSTALLATION
# ============================================================

os.chdir(os.path.dirname(os.path.abspath(__file__)))

try:
    from PIL import Image, ImageDraw, ImageFont, ImageTk
except ImportError:
    import subprocess

    print("Instaluji Pillow...")
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "Pillow"
    ])

    from PIL import Image, ImageDraw, ImageFont, ImageTk


if SIMULATE:
    import tkinter as tk


# ============================================================
# MATRIX SIMULATOR
# ============================================================

if SIMULATE:

    class TKMatrixSimulator:

        def __init__(self, width, height, pixel_size=10):

            self.width = width
            self.height = height
            self.pixel_size = pixel_size
            self.closed = False

            self.root = tk.Tk()
            self.root.title("MATRIX AI 64")
            self.root.resizable(False, False)

            canvas_w = width * pixel_size
            canvas_h = height * pixel_size

            self.canvas = tk.Canvas(
                self.root,
                width=canvas_w,
                height=canvas_h,
                bg="black",
                highlightthickness=0
            )

            self.canvas.pack()

            self.tk_image = None

            self.label = tk.Label(
                self.canvas,
                image=None,
                bg="black"
            )

            self.label.place(x=0, y=0)

            self.root.protocol(
                "WM_DELETE_WINDOW",
                self.close
            )

            self.root.update()

        def close(self):
            self.closed = True
            self.root.destroy()

        def SetImage(self, pil_image):

            if self.closed:
                raise SystemExit

            scaled = pil_image.resize(
                (
                    self.width * self.pixel_size,
                    self.height * self.pixel_size
                ),
                Image.Resampling.NEAREST
            )

            self.tk_image = ImageTk.PhotoImage(scaled)

            self.label.config(image=self.tk_image)

            self.root.update()


    matrix = TKMatrixSimulator(
        WIDTH,
        HEIGHT,
        pixel_size=10
    )

else:

    from rgbmatrix import RGBMatrix, RGBMatrixOptions

    options = RGBMatrixOptions()

    options.rows = 64
    options.cols = 64
    options.chain_length = 1
    options.parallel = 1
    options.hardware_mapping = "regular"
    options.gpio_slowdown = 4

    matrix = RGBMatrix(options=options)


# ============================================================
# AI COMMUNICATION
# ============================================================

conversation_history = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


def ask_ai(question):

    global conversation_history

    if not AI_URL.startswith("https://"):
        return "Neplatna HTTPS adresa AI."

    if not AI_KEY:
        return "Chybi API klic MATRIX AI KEY."

    if "TVUJ-SERVER" in AI_URL:
        return "Nejprve nastav adresu sve AI."

    if AI_MODEL == "NAZEV-MODELU":
        return "Nejprve nastav nazev modelu."

    conversation_history.append({
        "role": "user",
        "content": question
    })

    # Uchovani poslednich zprav.
    conversation_history = [
        conversation_history[0]
    ] + conversation_history[-MAX_HISTORY:]

    payload = {
        "model": AI_MODEL,
        "messages": conversation_history,
        "temperature": 0.7
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        AI_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + AI_KEY
        },
        method="POST"
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=AI_TIMEOUT
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        answer = result["choices"][0]["message"]["content"]

        # Nektera API vraceji obsah jako seznam bloku.
        if isinstance(answer, list):
            answer = " ".join(
                str(part.get("text", ""))
                if isinstance(part, dict)
                else str(part)
                for part in answer
            )

        answer = str(answer).strip()

        conversation_history.append({
            "role": "assistant",
            "content": answer
        })

        return answer or "AI vratila prazdnou odpoved."

    except urllib.error.HTTPError as e:

        details = e.read().decode(
            "utf-8", errors="replace"
        )

        print("HTTP chyba:", e.code, details)

        return "Chyba AI serveru: " + str(e.code)

    except urllib.error.URLError as e:

        print("Chyba pripojeni:", e)

        return "AI neni dostupna."

    except Exception as e:

        print("Chyba AI:", repr(e))

        return "Chyba komunikace s AI."


# ============================================================
# INPUT AND AI WORKER
# ============================================================

question_queue = queue.Queue()
answer_queue = queue.Queue()

stop_event = threading.Event()


def keyboard_worker():

    print("\n================================")
    print("       MATRIX AI 64")
    print("================================")
    print("Napis otazku a stiskni ENTER.")
    print("Pro ukonceni napis /quit.\n")

    while not stop_event.is_set():

        try:
            question = input("Ty: ")

        except EOFError:
            break

        question = question.strip()

        if question.lower() == "/quit":
            stop_event.set()
            break

        if question:
            question_queue.put(question)


def ai_worker():

    while not stop_event.is_set():

        try:
            question = question_queue.get(timeout=0.2)

        except queue.Empty:
            continue

        answer_queue.put("AI premysli...")

        answer = ask_ai(question)

        answer_queue.put(answer)

        question_queue.task_done()


# ============================================================
# START BACKGROUND THREADS
# ============================================================

threading.Thread(
    target=keyboard_worker,
    daemon=True
).start()

threading.Thread(
    target=ai_worker,
    daemon=True
).start()


# ============================================================
# ANIMATION ENGINE
# ============================================================

def main():

    image = Image.new(
        "RGB",
        (WIDTH, HEIGHT)
    )

    draw = ImageDraw.Draw(image)

    try:
        default_font = ImageFont.load_default()
    except Exception:
        default_font = None

    scrolling_text = "MATRIX AI 64 - SYSTEM READY"

    text_x = WIDTH
    text_y = 24

    frame = 0

    while not stop_event.is_set():

        # Nacteni nove odpovedi AI.
        try:

            while True:

                new_answer = answer_queue.get_nowait()

                scrolling_text = new_answer
                text_x = WIDTH

                print("\nMATRIX AI:", new_answer)

        except queue.Empty:
            pass

        # 1. Pulzujici pozadi.

        bg_r = int(
            12 + 12 * math.sin(frame * 0.05)
        )

        draw.rectangle(
            (0, 0, WIDTH, HEIGHT),
            fill=(bg_r, 4, 20)
        )

 
        # 4. Bezici text.

        if default_font:

            draw.text(
                (text_x, text_y),
                scrolling_text,
                fill=(255, 255, 255),
                font=default_font
            )

            text_width = draw.textbbox(
                (0, 0),
                scrolling_text,
                font=default_font
            )[2]

            text_x -= 1

            if text_x < -text_width:
                text_x = WIDTH

        # 5. Odeslani obrazu na displej.

        matrix.SetImage(image)

        frame += 1

        time.sleep(0.02)


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nMATRIX AI ukoncena.")

    except SystemExit:
        print("\nDisplej byl zavren.")

    finally:
        stop_event.set()

        if not SIMULATE:
            matrix.Clear()
