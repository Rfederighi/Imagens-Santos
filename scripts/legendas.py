"""Padroniza as fotos (16:9) e escreve a legenda no canto inferior esquerdo.
Entrada: fotos/<nome>.jpg  Saída: fotos/padrao/<nome>.jpg
Capa: 1200x675. Segunda foto: 1072x603. Legenda branca em fundo escuro ou preta em fundo claro,
conforme a luminosidade do canto da foto."""
import json, os
from PIL import Image, ImageDraw, ImageFont, ImageStat
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = next(p for p in ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if os.path.exists(p))
leg = json.load(open(os.path.join(BASE, "scripts/legendas.json"), encoding="utf-8"))
os.makedirs(os.path.join(BASE, "fotos/padrao"), exist_ok=True)
for nome, (texto, foco) in leg.items():
    W, H = (1200, 675) if nome.endswith("capa") else (1072, 603)
    im = Image.open(os.path.join(BASE, "fotos", nome + ".jpg")).convert("RGB")
    w, h = im.size
    if w / h > W / H:  # larga demais: corta laterais
        nw = round(h * W / H); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
    else:              # alta demais: corta em cima/embaixo, centrada no foco
        nh = round(w * H / W); y = int(max(0, min(h - nh, foco * h - nh / 2))); im = im.crop((0, y, w, y + nh))
    im = im.resize((W, H), Image.LANCZOS)
    f = ImageFont.truetype(FONTE, 24)
    m, px, py = 22, 16, 10
    tw = f.getlength(texto); bb = f.getbbox("Ágy"); th = bb[3] - bb[1]
    box = (m, H - m - th - 2 * py, m + tw + 2 * px, H - m)
    lum = ImageStat.Stat(im.crop(box).convert("L")).mean[0]
    fundo, cor = ((0, 0, 0, 150), (255, 255, 255)) if lum < 150 else ((255, 255, 255, 190), (20, 20, 20))
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fundo)
    d.text((box[0] + px, box[1] + py - bb[1]), texto, font=f, fill=cor)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    im.save(os.path.join(BASE, "fotos/padrao", nome + ".jpg"), quality=82, optimize=True, progressive=True)
    print(nome, im.size, "claro" if lum >= 150 else "escuro")
