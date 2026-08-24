import tkinter as tk

from config import NAMES
from estilos import (BOTON_Y, CAJA, CENTRO, CH, CONT_GAP, CONT_H, CONT_W,
                     CONT_Y, CW, FAM_MONO, FAM_UI, MAQ, MOTOR_H, SELECCION,
                     TOLVA_H, TOLVA_W, TRAY, rrect)
import imagenes

COLORES = ["#e0392b", "#1fa463", "#1f7fd4"]
SUAVES = ["#f6d7d3", "#d2f0e0", "#d3e5f8"]


class Maquina(tk.Canvas):
    def __init__(self, parent, app):
        super().__init__(parent, width=CW, height=CH, highlightthickness=0)
        self.app = app
        self.pack(fill="both", expand=True)
        self.bind("<Button-1>", self._click)
        self.bind("<Configure>", self._resize)
        self.k = 1.0
        self.ox = self.oy = 0
        self.frame = 0
        self.hot = []
        self.img, self.big = imagenes.cargar(self.k)

    # El dibujo se define en coordenadas base CW x CH y se escala al
    # tamano real del panel, centrandolo.
    def _resize(self, e):
        k = min(e.width / CW, e.height / CH)
        if k <= 0:
            return
        self.ox = (e.width - CW * k) / 2
        self.oy = (e.height - CH * k) / 2
        if abs(k - self.k) > 0.02:
            self.k = k
            self.img, self.big = imagenes.cargar(k)
        self.draw()

    def px(self, x):
        return x * self.k + self.ox

    def py(self, y):
        return y * self.k + self.oy

    def s(self, v):
        return v * self.k

    def f(self, familia, tam, *estilo):
        return (familia, max(6, int(tam * self.k)), *estilo)

    def w(self, v):
        return max(1, int(self.s(v)))

    def _cont(self, i):
        total = 3 * CONT_W + 2 * CONT_GAP
        x = (CW - total) / 2 + i * (CONT_W + CONT_GAP)
        return x, CONT_Y, x + CONT_W, CONT_Y + CONT_H

    def _salida(self, i):
        x1, y1, x2, y2 = self._cont(i)
        return (x1 + x2) / 2, y2 + MOTOR_H + 6

    def _zona(self, x1, y1, x2, y2, cmd):
        self.hot.append((self.px(x1), self.py(y1),
                         self.px(x2), self.py(y2), cmd))

    def _click(self, e):
        if not self.app.on or self.app.anim:
            return
        for x1, y1, x2, y2, cmd in self.hot:
            if x1 <= e.x <= x2 and y1 <= e.y <= y2:
                cmd()
                return

    def _rr(self, x1, y1, x2, y2, r=16, **kw):
        if "width" in kw:
            kw["width"] = self.w(kw["width"])
        return rrect(self, self.px(x1), self.py(y1), self.px(x2),
                     self.py(y2), r=self.s(r), **kw)

    def _rect(self, x1, y1, x2, y2, **kw):
        if "width" in kw:
            kw["width"] = self.w(kw["width"])
        return self.create_rectangle(self.px(x1), self.py(y1),
                                     self.px(x2), self.py(y2), **kw)

    def _linea(self, x1, y1, x2, y2, **kw):
        if "width" in kw:
            kw["width"] = self.w(kw["width"])
        return self.create_line(self.px(x1), self.py(y1),
                                self.px(x2), self.py(y2), **kw)

    def _texto(self, x, y, **kw):
        return self.create_text(self.px(x), self.py(y), **kw)

    def _pill(self, x1, y1, x2, y2, txt, color, cmd, fg="#ffffff"):
        self._rr(x1, y1, x2, y2, r=(y2 - y1) / 2, fill=color, outline="")
        self._texto((x1 + x2) / 2, (y1 + y2) / 2, text=txt, fill=fg,
                    font=self.f(FAM_UI, 11, "bold"))
        self._zona(x1, y1, x2, y2, cmd)

    def draw(self):
        a = self.app
        self.configure(bg=MAQ["fondo"])
        self.delete("all")
        self.hot = []

        self._vitrina()
        self._rampas()
        for i in range(3):
            self._contenedor(i)
        self._bandeja()

        self._pill(CW * 0.11, BOTON_Y, CW * 0.62, BOTON_Y + 44,
                   "METER MONEDA", COLORES[0] if a.on else MAQ["borde"],
                   a.moneda)
        self._led(CW * 0.72, BOTON_Y + 2, "LED", a.ultimo_exito)

        self._texto(CW / 2, 36, text="Simulador Vending", fill=MAQ["texto"],
                    font=self.f(FAM_MONO, 15, "bold"))
        self._texto(CW - 26, 36, anchor="e", text="reiniciar",
                    fill=MAQ["texto_suave"],
                    font=self.f(FAM_UI, 9, "underline"))
        self._zona(CW - 100, 24, CW - 22, 50, a.reiniciar)

        if not a.on:
            self._rect(*CAJA, fill=MAQ["fondo"], stipple="gray50", outline="")
            self._texto(CW / 2, CH / 2 - 10, text="MAQUINA APAGADA",
                        fill=MAQ["texto"], font=self.f(FAM_MONO, 15, "bold"))
            self._texto(CW / 2, CH / 2 + 18, fill=MAQ["texto_suave"],
                        font=self.f(FAM_UI, 10),
                        text="Compila tu control.v y se encendera")

    # Vitrina de acrilico: caja transparente con paredes visibles
    def _vitrina(self):
        x1, y1, x2, y2 = CAJA
        self._rect(x1 + 5, y1 + 6, x2 + 5, y2 + 6, fill=MAQ["sombra"],
                   outline="")
        self._rect(x1, y1, x2, y2, fill=MAQ["vidrio"], outline=MAQ["borde"],
                   width=3)
        self._rect(x1 + 7, y1 + 7, x2 - 7, y2 - 7, fill="",
                   outline=MAQ["borde_suave"], width=1)
        # Brillo de la pared frontal
        self._linea(x1 + 16, y1 + 18, x1 + 16, y2 - 18,
                    fill=MAQ["vidrio_hi"], width=3)
        # Repisa donde se apoyan los dispensadores
        rep = CONT_Y + CONT_H
        self._linea(x1 + 4, rep, x2 - 4, rep, fill=MAQ["borde"], width=2)
        self._linea(x1 + 4, rep + MOTOR_H, x2 - 4, rep + MOTOR_H,
                    fill=MAQ["borde"], width=2)

    # Embudo en V y tolva central, como el acrilico de la maquina real
    def _rampas(self):
        cx, cy = CENTRO
        xl, xr = CAJA[0] + 10, CAJA[2] - 10
        y_alto = CONT_Y + CONT_H + MOTOR_H + 26
        y_bajo = cy - TOLVA_H / 2 + 8
        gap = TOLVA_W / 2 - 4
        grosor = 11
        for x_ext, x_int in ((xl, cx - gap), (xr, cx + gap)):
            self.create_polygon(
                self.px(x_ext), self.py(y_alto),
                self.px(x_int), self.py(y_bajo),
                self.px(x_int), self.py(y_bajo + grosor),
                self.px(x_ext), self.py(y_alto + grosor),
                fill=MAQ["vidrio_hi"], outline=MAQ["borde"], width=self.w(2))
        self._tolva()

    # Tolva: cajon de acrilico que recoge lo que baja por la V
    def _tolva(self):
        cx, cy = CENTRO
        w, h = TOLVA_W / 2, TOLVA_H / 2
        boca = w * 0.34
        self.create_polygon(
            self.px(cx - w), self.py(cy - h), self.px(cx + w), self.py(cy - h),
            self.px(cx + boca), self.py(cy + h),
            self.px(cx - boca), self.py(cy + h),
            fill=MAQ["vidrio_hi"], outline=MAQ["borde"], width=self.w(2))
        self._linea(cx - w + 12, cy - h + 10, cx - boca + 6, cy + h - 8,
                    fill=MAQ["borde_suave"], width=1)
        self._linea(cx + w - 12, cy - h + 10, cx + boca - 6, cy + h - 8,
                    fill=MAQ["borde_suave"], width=1)

    def _contenedor(self, i):
        a = self.app
        x1, y1, x2, y2 = self._cont(i)
        sel = (i == a.sel)
        cx = (x1 + x2) / 2

        self._rect(x1, y1, x2, y2, fill=SUAVES[i] if sel else MAQ["vidrio"],
                   outline=SELECCION[0] if sel else MAQ["borde"],
                   width=3 if sel else 1)

        r_bola = CONT_W * 0.15
        for dx, dy in ((-0.15, 0.28), (0.15, 0.28), (0, 0.50),
                       (-0.15, 0.72), (0.15, 0.72)):
            bx, by = cx + CONT_W * dx, y1 + CONT_H * dy
            if i in self.img:
                self.create_image(self.px(bx), self.py(by),
                                  image=self.img[i])
            else:
                self.create_oval(self.px(bx - r_bola), self.py(by - r_bola),
                                 self.px(bx + r_bola), self.py(by + r_bola),
                                 fill=COLORES[i], outline="")
        self._texto(cx, y1 + 17, text=f"{NAMES[i].upper()}  ({i})",
                    fill=COLORES[i], font=self.f(FAM_UI, 10, "bold"))

        my1, my2 = y2, y2 + MOTOR_H
        girando = (a.motor_activo == i)
        self._rect(x1, my1, x2, my2, fill=SUAVES[i],
                   outline=SELECCION[0] if girando else MAQ["borde"],
                   width=3 if girando else 1)
        if self._tiene_motor_img():
            self._motor(i, self.frame if girando else 0)
        else:
            self.create_oval(self.px(cx - 30), self.py((my1 + my2) / 2 - 30),
                             self.px(cx + 30), self.py((my1 + my2) / 2 + 30),
                             fill=COLORES[i], outline=MAQ["borde"],
                             width=self.w(2))
        self._zona(x1, y1, x2, my2, lambda: a.elegir(i))

    def _tiene_motor_img(self):
        return "stepper_1" in self.big

    def _motor(self, i, frame):
        img = self.big.get(f"stepper_{frame + 1}") or self.big.get("stepper_1")
        if not img:
            return
        x1, _, x2, y2 = self._cont(i)
        self.create_image(self.px((x1 + x2) / 2), self.py(y2 + MOTOR_H / 2),
                          image=img, tags=f"motor{i}")

    def _led(self, x, y, texto, encendido):
        d = 36
        self.create_oval(self.px(x), self.py(y), self.px(x + d),
                         self.py(y + d),
                         fill="#9b59b6" if encendido else MAQ["vidrio"],
                         outline="#8e44ad" if encendido else MAQ["borde"],
                         width=self.w(2))
        self._texto(x + d / 2, y + d + 13, text=texto, fill=MAQ["texto_suave"],
                    font=self.f(FAM_UI, 9, "bold"))

    def _bandeja(self):
        a = self.app
        bx, by = (TRAY[0] + TRAY[2]) / 2, (TRAY[1] + TRAY[3]) / 2
        self._rect(*TRAY, fill=MAQ["vidrio_hi"], outline=MAQ["borde"],
                   width=2)
        self._linea(TRAY[0] + 10, TRAY[3] - 16, TRAY[2] - 10, TRAY[3] - 16,
                    fill=MAQ["borde_suave"], width=1)
        if a.tray is not None and not a.anim:
            self._bola(bx, by - 6, a.tray)
            self._texto(bx, TRAY[3] - 26, text="click para retirar",
                        fill=MAQ["texto_suave"], font=self.f(FAM_UI, 9))
        else:
            self._texto(bx, TRAY[3] - 26, text="Salida",
                        fill=MAQ["texto_suave"], font=self.f(FAM_UI, 9))
        self._zona(*TRAY, a.retirar)

    def _bola(self, x, y, i):
        if i in self.img:
            self.create_image(self.px(x), self.py(y), image=self.img[i],
                              tags="fall")
        else:
            r = CONT_W * 0.15
            self.create_oval(self.px(x - r), self.py(y - r), self.px(x + r),
                             self.py(y + r), fill=COLORES[i],
                             outline="", tags="fall")

    def caer(self, i):
        self.app.anim = True
        self.app.motor_activo = i
        sx, sy = self._salida(i)
        cx, cy = CENTRO
        tx, ty = (TRAY[0] + TRAY[2]) / 2, (TRAY[1] + TRAY[3]) / 2 - 6

        def paso(n=0, pasos=55):
            self.delete("fall")
            if n > pasos:
                self.app.anim = False
                self.app.motor_activo = None
                self.draw()
                return
            if self._tiene_motor_img() and n % 3 == 0:
                self.frame ^= 1
                self.delete(f"motor{i}")
                self._motor(i, self.frame)
            t = n / pasos
            if t < 0.55:
                u = t / 0.55
                x, y = sx + (cx - sx) * u, sy + (cy - sy) * u
            else:
                u = (t - 0.55) / 0.45
                x, y = cx + (tx - cx) * u, cy + (ty - cy) * u * u
            self._bola(x, y, i)
            self.after(35, lambda: paso(n + 1))
        paso()
