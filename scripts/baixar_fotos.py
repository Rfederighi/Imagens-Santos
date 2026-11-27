"""Baixa as fotos do Wikimedia Commons listadas em fotos.json, redimensiona para e-mail e grava em fotos/.
Também grava fotos/CREDITOS.md com autor e licença de cada foto (exigência das licenças CC)."""
import io, json, os, re, time, urllib.parse
import requests
from PIL import Image

UA = {"User-Agent": "ImagensSantosKWMar/1.0 (https://github.com/rfederighi/imagens-santos)"}
API = "https://commons.wikimedia.org/w/api.php"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lista = json.load(open(os.path.join(RAIZ, "scripts", "fotos.json"), encoding="utf-8"))
os.makedirs(os.path.join(RAIZ, "fotos"), exist_ok=True)
creditos = ["# Créditos das fotos", "", "Todas do Wikimedia Commons. Ao usar, manter o crédito do autor e a licença.", "",
            "| Arquivo | Original no Commons | Autor | Licença |", "|---|---|---|---|"]

def pegar(titulo):
    for tentativa in range(6):
        r = requests.get(API, params={"action": "query", "titles": "File:" + titulo, "prop": "imageinfo",
                                      "iiprop": "url|extmetadata", "iiurlwidth": 1280, "format": "json"},
                         headers=UA, timeout=30)
        if r.status_code == 200:
            ii = list(r.json()["query"]["pages"].values())[0]["imageinfo"][0]
            for u in (ii.get("thumburl"), ii["url"]):
                if not u:
                    continue
                d = requests.get(u, headers=UA, timeout=60)
                if d.status_code == 200:
                    try:
                        return Image.open(io.BytesIO(d.content)).convert("RGB"), ii
                    except Exception:
                        pass
        time.sleep(5 * (tentativa + 1))
    raise SystemExit("Falhou: " + titulo)

for destino, titulo in lista.items():
    im, ii = pegar(titulo)
    largura = 1200 if destino.endswith("-capa.jpg") else 1072
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    im.save(os.path.join(RAIZ, "fotos", destino), "JPEG", quality=80, optimize=True, progressive=True)
    m = ii.get("extmetadata", {})
    autor = re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip()
    lic = m.get("LicenseShortName", {}).get("value", "")
    pag = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(titulo.replace(" ", "_"))
    creditos.append(f"| {destino} | [{titulo}]({pag}) | {autor} | {lic} |")
    print("ok", destino, im.size)
    time.sleep(2)

open(os.path.join(RAIZ, "fotos", "CREDITOS.md"), "w", encoding="utf-8").write("\n".join(creditos) + "\n")
