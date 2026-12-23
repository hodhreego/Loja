# -*- coding: utf-8 -*-
"""Gera og-cascavel.jpg (1200x630): as 4 apostilas principais do edital 440/2026
(Professor Anos Iniciais, Professor de Educação Infantil, Médico 40h Generalista
e Enfermeiro), para a prévia do link no WhatsApp/Facebook."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CAPAS = [
    "img/concurso-professor-anos-iniciais-2027-1.jpg",
    "img/concurso-professor-ed-infantil-2027-1.jpg",
    "img/breve-medico-40h-generalista-1.jpg",
    "img/breve-enfermeiro-1.jpg",
]
W, H = 1200, 630
NAVY = (15, 37, 71)
GOLD = (201, 162, 39)


def fonte(tam, negrito=True):
    for nome in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrito
                 else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(nome):
            return ImageFont.truetype(nome, tam)
    return ImageFont.load_default()


img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 118], fill=(27, 58, 107))
d.rectangle([0, 118, W, 124], fill=GOLD)
d.text((36, 22), "Concurso Prefeitura de Cascavel 2027", font=fonte(44), fill=(255, 255, 255))
d.text((36, 76), "Edital nº 440/2026 · banca FAFIPA · prova 28/02/2027 · eduloja.com",
       font=fonte(27, False), fill=(233, 212, 142))

# 4 capas lado a lado, altura útil 124..630
larg = (W - 72 - 24 * 3) // 4
alt = int(larg * 1416 / 1000)  # proporção das capas
topo = 124 + (H - 124 - alt) // 2
rodape = topo + alt
total = larg * 4 + 24 * 3
x = (W - total) // 2
for rel in CAPAS:
    capa = Image.open(os.path.join(HERE, rel)).convert("RGB").resize((larg, alt), Image.LANCZOS)
    img.paste(capa, (x, topo))
    d.rectangle([x, topo, x + larg - 1, rodape - 1], outline=GOLD, width=3)
    x += larg + 24

img.save(os.path.join(HERE, "og-cascavel.jpg"), quality=86, optimize=True)
print("ok og-cascavel.jpg", img.size)
