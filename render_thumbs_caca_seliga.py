# -*- coding: utf-8 -*-
"""Previas dos pacotes de CACA-PALAVRAS Se Liga (08/12/2026).
PDF de 24 paginas: ano todo (1-6), 1o tri (7-12), 2o tri (13-18), 3o tri (19-24); cada bloco = colmeia(3) + quadrados(3).
Imagem 1 = p1 (colmeia ano todo, sem tarja); 2 = p4 (quadrados ano todo); 3 = p7 (colmeia 1o tri);
4 = p16 (quadrados 2o tri); 5 = p19 (colmeia 3o tri) -> 2-5 com tarja AMOSTRA + copia limpa -p.jpg.
Uso: python render_thumbs_caca_seliga.py"""
import os, sys, glob
import fitz
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from tarja_forte_cn import tarja_forte
from cor_produto import cor_produto
IMG = os.path.join(AQUI, 'img')
BASE = r'A:\Claude.ai\Materiais\Colmeias-3o-trimestre\se-liga-caca-palavras'
def base_slug(key):
    d, s = key.split('-', 1); s = s.lower()
    return {'MAT': 'se-liga-' + s, 'REC': 'se-liga-rec-' + s, 'EF': 'ef-' + s, 'ING': 'ing-' + s}[d]
def render(doc, i, larg):
    pg = doc[i]; z = larg / pg.rect.width
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB, alpha=False)
    return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
def salva(im, slug, k):
    im.save(os.path.join(IMG, '%s-%d.jpg' % (slug, k)), 'JPEG', quality=86, optimize=True)
    im.save(os.path.join(IMG, '%s-%d.webp' % (slug, k)), 'WEBP', quality=84, method=6)
for key in sorted(os.listdir(BASE)):
    pdfs = glob.glob(os.path.join(BASE, key, '*.pdf'))
    if not pdfs: continue
    b = base_slug(key); slug = 'caca-' + b
    doc = fitz.open(pdfs[0]); assert len(doc) == 24, (key, len(doc))
    C = cor_produto(b)
    salva(render(doc, 0, 1000), slug, 1)
    for k, i in zip((2, 3, 4, 5), (3, 6, 15, 18)):
        im = render(doc, i, 827)
        im.save(os.path.join(IMG, '%s-%d-p.jpg' % (slug, k)), 'JPEG', quality=84, optimize=True)
        salva(tarja_forte(im, cor=C[0], borda=C[1], negrito=True), slug, k)
    print('ok', slug)
