# -*- coding: utf-8 -*-
"""Previas dos produtos SE LIGA na loja (07/12/2026, pedido do Prof. Rodrigo):
   1) capa (nao mexe)
   2) pagina de questoes do 1o trimestre, 3) do 2o, 4) do 3o (pedido 07/12/2026); falta trimestre -> principal/extraordinario
   5) Memorex
Tarja AMOSTRA em todas as imagens 2-5 (capa sem tarja) -> usadas na pagina do produto/zoom.
   Copia LIMPA img/<slug>-<k>-p.jpg (sem tarja) -> usada so no card da prateleira (pedido 07/12/2026).
Uso: python render_thumbs_seliga_questoes.py [slug ...]"""
import os, re, sys, shutil
import fitz
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from render_thumbs_seliga import cor_score
from tarja_forte_cn import tarja_forte
from cor_produto import cor_produto
IMG = os.path.join(AQUI, 'img'); BKP = os.path.join(IMG, 'versao-anterior-miniaturas-2026-12-07c'); os.makedirs(BKP, exist_ok=True)
M = r'A:\Claude.ai\Materiais'
S = {'6': '6-ano', '7': '7-ano', '8': '8-ano', '9': '9-ano', '1em': '1-serie-em', '2em': '2-serie-em', '3em': '3-serie-em'}
P = {}
for k, p in S.items():
    P['se-liga-' + k] = M + r'\Matematica\Avaliacoes-Finais\%s-matematica\se-liga-2026.pdf' % p
    P['ef-' + k] = M + r'\Educacao-Financeira\Avaliacoes-Finais\%s\se-liga-educacao-financeira.pdf' % p
for k in ('6', '9', '3em'): P['se-liga-rec-' + k] = M + r'\Matematica\Avaliacoes-Finais\%s-recomposicao\se-liga-2026.pdf' % S[k]
for k in ('6', '7', '8', '9'): P['ing-' + k] = M + r'\Ingles\Avaliacoes-Finais\%s-ingles\se-liga-ingles.pdf' % S[k]
FORA = ('GABARITO OFICIAL', 'RESOLU', 'MEMOREX', 'Gabarito:', 'COMO APLICAR', 'ANÁLISE', 'ZipGrade', 'Leitura do gabarito', 'PLANO')
ALT = re.compile(r'(?m)^\s*[A-E]\)')
def eh_questao(t):
    if any(f in t for f in FORA): return False
    return len(ALT.findall(t)) >= 8 or (t.count('Resposta') >= 2 and 'Hd' in t) or len(re.findall(r'(?m)^\s*\d{1,2}\s*$', t)) >= 3 and len(ALT.findall(t)) >= 4
def render(doc, i, larg=1000):
    pg = doc[i]; z = larg / pg.rect.width
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB, alpha=False)
    return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
def salva(im, slug, k):
    for e in ('jpg', 'webp'):
        f = os.path.join(IMG, '%s-%d.%s' % (slug, k, e))
        if os.path.exists(f) and not os.path.exists(os.path.join(BKP, os.path.basename(f))): shutil.copy2(f, BKP)
    im.save(os.path.join(IMG, '%s-%d.jpg' % (slug, k)), 'JPEG', quality=86, optimize=True)
    im.save(os.path.join(IMG, '%s-%d.webp' % (slug, k)), 'WEBP', quality=84, method=6)
def fontes(slug):
    """[tri1, tri2, tri3, principal, extraordinario...] (None quando o trimestre nao existe)"""
    pdf = P[slug]; d = os.path.dirname(pdf); out = []
    for t in ('1', '2', '3'):
        f = os.path.join(d, '%sº trimestre' % t, 'se-liga-%s-trimestre.pdf' % t)
        out.append(f if os.path.exists(f) else None)
    out.append(pdf)
    for e in ('se-liga-extraordinario.pdf', 'se-liga-ingles-extraordinario.pdf'):
        f = os.path.join(d, e)
        if os.path.exists(f): out.append(f)
    return out
def gera(slug):
    pdf = P[slug]
    if not os.path.exists(pdf): print('FALTA', slug, pdf); return
    fs = fontes(slug); docs = [fitz.open(f) if f else None for f in fs]
    porf = []
    for doc in docs:
        if doc is None: porf.append([]); continue
        tx = [doc[i].get_text() or '' for i in range(len(doc))]
        c = [i for i in range(1, len(doc)) if eh_questao(tx[i])]
        porf.append(sorted(c, key=lambda i: -cor_score(doc[i])))
    esc = []
    # imagem 2 = 1o tri, 3 = 2o tri, 4 = 3o tri; se faltar, usa principal/extraordinario
    extra = [(di, i) for di in range(3, len(docs)) for i in porf[di]]
    for di in range(3):
        if porf[di]: esc.append((di, porf[di][0]))
        elif extra: esc.append(extra.pop(0))
    resto = [(di, i) for di in range(len(docs)) for i in porf[di][1:] if (di, i) not in esc] + extra
    while len(esc) < 3 and resto: esc.append(resto.pop(0))
    if len(esc) < 3: print('POUCAS', slug, porf); return
    d0 = docs[3]; tx0 = [d0[i].get_text() or '' for i in range(len(d0))]
    memo = next((i for i in range(1, len(d0)) if 'MEMOREX' in tx0[i][:400].upper()), None)
    tarja = True  # 07/12/2026: tarja AMOSTRA em todas as imagens 2-5 (pedido do Prof. Rodrigo)
    C = cor_produto(slug) if tarja else None
    lst = [(docs[di], i) for di, i in esc] + ([(d0, memo)] if memo is not None else ([(docs[resto[0][0]], resto[0][1])] if resto else []))
    for k, (doc, i) in zip((2, 3, 4, 5), lst):
        im = render(doc, i, 827 if tarja else 1000)
        im.save(os.path.join(IMG, '%s-%d-p.jpg' % (slug, k)), 'JPEG', quality=84, optimize=True)  # limpa, prateleira
        if tarja: im = tarja_forte(im, cor=C[0], borda=C[1], negrito=True)
        salva(im, slug, k)
    nomes = [os.path.basename(fs[di])[:22] + ' p%d' % (i + 1) for di, i in esc]
    print('ok %-14s %s | memorex p%s' % (slug, nomes, memo + 1 if memo is not None else '-'))
if __name__ == '__main__':
    for s in (sys.argv[1:] or list(P)): gera(s)
