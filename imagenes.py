import os
import tkinter as tk

from config import BG, IMG
from estilos import CONT_W, MOTOR_H

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

EXTS = ("png", "gif", "jpg", "jpeg")


def _ruta(nombre):
    for ext in EXTS:
        p = os.path.join(IMG, f"{nombre}.{ext}")
        if os.path.isfile(p):
            return p
    return None


# Escala manteniendo el aspect ratio (entra dentro de la caja)
def _load(path, box):
    try:
        if Image:
            im = Image.open(path).convert("RGBA")
            im.thumbnail(box)
            return ImageTk.PhotoImage(im)
        im = tk.PhotoImage(file=path)
        k = max(1, -(-im.width() // box[0]), -(-im.height() // box[1]))
        return im.subsample(k, k)
    except Exception:
        return None


def _load_cover(path, size):
    try:
        if not Image:
            return None
        im = Image.open(path).convert("RGBA")
        tw, th = size
        esc = max(tw / im.width, th / im.height)
        im = im.resize((int(im.width * esc) + 1, int(im.height * esc) + 1))
        x, y = (im.width - tw) // 2, (im.height - th) // 2
        return ImageTk.PhotoImage(im.crop((x, y, x + tw, y + th)))
    except Exception:
        return None


def cargar(k=1.0):
    esc = lambda w, h: (max(int(w * k), 8), max(int(h * k), 8))
    productos, extras = {}, {}
    for i in range(3):
        if (p := _ruta(str(i))) and (r := _load(p, esc(CONT_W - 60, 44))):
            productos[i] = r
    mbox = esc(CONT_W - 10, MOTOR_H - 8)
    for nombre in ("stepper_1", "stepper_2"):
        if (p := _ruta(nombre)) and (r := _load(p, mbox)):
            extras[nombre] = r
    return productos, extras


def cargar_fondo_tema(nombre_archivo, size=(900, 760)):
    if not nombre_archivo:
        return None
    p = os.path.join(BG, nombre_archivo)
    return _load_cover(p, size) if os.path.isfile(p) else None
