#!/usr/bin/env python3
"""Gera as artes de um anúncio de casa de temporada a partir de um JSON.

Uso: python3 gerar_artes.py anuncio.json pasta_de_saida

Saída: 1-capa.jpg, 2-*.jpg, ... (1080x1080), stories.jpg e reels.jpg (1080x1920)
e conferencia.jpg, com tudo lado a lado. Formato do JSON: references/exemplo.json.
Precisa de Pillow e de Chrome ou Chromium.
"""

from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

NAVEGADORES = (
    "google-chrome",
    "chromium",
    "chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)
CSS = """*{margin:0;box-sizing:border-box}
body{width:1080px;height:%(h)dpx;overflow:hidden;font-family:Montserrat,'Avenir Next',Arial,sans-serif;color:#FFF8EA;position:relative;background:%(fundo)s}
.p{position:absolute;inset:0;background-size:cover}.g{position:absolute;inset:0}
h1{position:absolute;font-weight:800;letter-spacing:-.035em;line-height:.95}
.t{position:absolute;font-weight:600;line-height:1.3}
.d{font-weight:800;letter-spacing:-.02em}
.l{display:flex;justify-content:space-between;align-items:center;padding:19px 0;border-top:2px solid rgba(255,248,234,.28)}"""


def texto(valor: str) -> str:
    return html.escape(valor).replace("\n", "<br>")


def rgb(cor: str) -> str:
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", cor):
        raise SystemExit(f"cor inválida: {cor} (use #RRGGBB)")
    return ",".join(str(int(cor[i : i + 2], 16)) for i in (1, 3, 5))


class Gerador:
    def __init__(self, dados: dict, base: Path, saida: Path):
        self.dados, self.base, self.saida = dados, base, saida
        self.fundo = dados.get("cor_fundo", "#0E3F3C")
        self.sombra = rgb(dados.get("cor_sombra", "#082628"))
        rgb(self.fundo)
        self.chrome = next((c for c in map(shutil.which, NAVEGADORES) if c), None)
        if self.chrome is None:
            raise SystemExit("Chrome ou Chromium não encontrado")

    def foto(self, item: dict, extra: str = "") -> str:
        caminho = (self.base / item["foto"]).resolve()
        if not caminho.is_file():
            raise SystemExit(f"foto não encontrada: {caminho}")
        largura, altura = Image.open(caminho).size
        if min(largura, altura) < 1000:
            print(f"aviso: {caminho.name} tem {largura}x{altura}; pode ficar borrada")
        foco = html.escape(item.get("foco", "50% 50%"), quote=True)
        return (
            f'<div class=p style="background-image:url(\'{caminho.as_uri()}\');'
            f'background-position:{foco};{extra}"></div>'
        )

    def degrade(self, *paradas: tuple[float, int]) -> str:
        cores = ",".join(f"rgba({self.sombra},{a}) {p}%" for a, p in paradas)
        return f'<div class=g style="background:linear-gradient({cores})"></div>'

    def pagina(self, nome: str, altura: int, corpo: str) -> Path:
        destino = self.saida / f"{nome}.jpg"
        with tempfile.TemporaryDirectory() as tmp:
            fonte, png = Path(tmp) / "a.html", Path(tmp) / "a.png"
            css = CSS % {"h": altura, "fundo": self.fundo}
            fonte.write_text(f"<meta charset=utf8><style>{css}</style>{corpo}", encoding="utf-8")
            # Janela mais alta que a arte: o Chrome sem janela pode cortar o rodapé.
            subprocess.run(
                [self.chrome, "--headless", "--no-sandbox", "--hide-scrollbars",
                 "--allow-file-access-from-files", f"--user-data-dir={tmp}/perfil",
                 f"--window-size=1080,{altura + 200}", f"--screenshot={png}", fonte.as_uri()],
                capture_output=True, timeout=90, check=False,
            )
            if not png.is_file():
                raise SystemExit(f"o Chrome não gerou a arte {nome}")
            Image.open(png).convert("RGB").crop((0, 0, 1080, altura)).save(destino, quality=93)
        return destino

    def capa(self, c: dict) -> Path:
        return self.pagina("1-capa", 1080, f"""{self.foto(c)}
{self.degrade((.74, 0), (.4, 28), (0, 44), (0, 62), (.9, 86))}
<h1 style="left:64px;top:64px;font-size:{c.get('tamanho', 126)}px">{texto(c['titulo'])}</h1>
<div class=t style="left:64px;right:64px;bottom:64px;font-size:40px"><span class=d style="font-size:56px">{texto(c['destaque'])}</span><br>{texto(c['apoio'])}</div>""")

    def diferencial(self, n: int, c: dict) -> Path:
        no_topo = c.get("texto", "topo") == "topo"
        apoio = c.get("apoio", "")
        if no_topo:
            corpo = self.degrade((.78, 0), (.45, 24), (0, 38))
            posicao = "top:64px"
        else:
            corpo = self.degrade((0, 0), (0, 52), (.9, 84))
            posicao = "bottom:64px"
        linha = f'<div style="font-size:38px;margin-top:22px">{texto(apoio)}</div>' if apoio else ""
        corpo += (
            f'<div class=t style="left:64px;right:64px;{posicao}">'
            f'<h1 style="position:static;font-size:84px;line-height:1">{texto(c["titulo"])}</h1>{linha}</div>'
        )
        return self.pagina(f"{n}-diferencial", 1080, self.foto(c) + corpo)

    def datas(self, n: int, c: dict) -> Path:
        if not 1 <= len(c["linhas"]) <= 4:
            raise SystemExit("datas: use de 1 a 4 linhas")
        # Com menos linhas, a foto cresce para não sobrar vazio.
        foto = 250 + (4 - len(c["linhas"])) * 125
        linhas = "".join(
            f'<div class=l><div><div style="font-size:42px;font-weight:700;letter-spacing:-.02em">{texto(x["nome"])}</div>'
            f'<div style="font-size:31px;font-weight:500;opacity:.88;margin-top:2px">{texto(x["periodo"])}</div></div>'
            f'<div style="font-size:58px;font-weight:800;letter-spacing:-.03em;white-space:nowrap">{texto(x["preco"])}</div></div>'
            for x in c["linhas"]
        )
        return self.pagina(f"{n}-datas", 1080, f"""{self.foto(c, f'height:{foto}px;bottom:auto')}
<div style="position:absolute;left:64px;right:64px;top:{foto + 36}px"><h1 style="position:static;font-size:68px;margin-bottom:24px">{texto(c.get('titulo', 'Datas livres'))}</h1>{linhas}</div>
<div class=t style="left:64px;right:64px;bottom:44px;font-size:28px;font-weight:500;opacity:.88">{texto(c['rodape'])}</div>""")

    def vertical(self, nome: str, c: dict, base: int) -> Path:
        # base = espaço livre embaixo, que a interface do app cobre.
        fim = round(100 * (1920 - base - 90) / 1920)
        return self.pagina(nome, 1920, f"""{self.foto(c)}
{self.degrade((.72, 0), (.4, 28), (0, 40), (0, fim - 18), (.88, fim))}
<h1 style="left:72px;top:290px;font-size:{c.get('tamanho', 134)}px">{texto(c['titulo'])}</h1>
<div class=t style="left:72px;right:150px;bottom:{base}px;font-size:42px"><span class=d style="font-size:60px">{texto(c['destaque'])}</span><br>{texto(c['apoio'])}<br><span class=d style="font-size:52px">{texto(c['preco'])}</span> {texto(c['condicao'])}</div>""")

    def tudo(self) -> list[Path]:
        d = self.dados
        artes = [self.capa(d["capa"])]
        for c in d["diferenciais"]:
            artes.append(self.diferencial(len(artes) + 1, c))
        if d.get("datas"):
            artes.append(self.datas(len(artes) + 1, d["datas"]))
        verticais = [self.vertical("stories", d["vertical"], 400), self.vertical("reels", d["vertical"], 690)]
        folha = Image.new("RGB", (540 * len(artes) + 2 * 320, 569), "white")
        for i, a in enumerate(artes):
            folha.paste(Image.open(a).resize((540, 540)), (i * 540, 0))
        for i, a in enumerate(verticais):
            folha.paste(Image.open(a).resize((320, 569)), (540 * len(artes) + i * 320, 0))
        folha.save(self.saida / "conferencia.jpg", quality=92)
        return artes + verticais


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    config, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    saida.mkdir(parents=True, exist_ok=True)
    for arte in Gerador(json.loads(config.read_text(encoding="utf-8")), config.parent, saida).tudo():
        print(arte)
    print(saida / "conferencia.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
