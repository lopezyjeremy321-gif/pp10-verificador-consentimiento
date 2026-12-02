"""consent-check · uso:
  python -m consent_check escanear URL [--lang es|en] [--nombre cliente]   → informes/<nombre>/<fecha>/ (JSON, HTML, PDF) + diferencias con el anterior
  python -m consent_check prospectar LISTA.txt [--lang es|en]             → informes/prospeccion/<negocio>.pdf (una visita a la portada, sin aceptar)
Solo sitios propios o con autorización escrita del dueño. Pasivo: visita como un visitante, no envía formularios."""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path
from urllib.parse import urlsplit

from . import analisis as A
from . import escaner as S
from . import informe as I

ROOT = Path(__file__).resolve().parent.parent
INFORMES = ROOT / "informes"


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "sitio"


def escanear(url: str, nombre: str | None, lang: str) -> Path:
    nombre = _slug(nombre or urlsplit(url).hostname or "sitio")
    carpeta = INFORMES / nombre / time.strftime("%Y-%m-%d_%H%M")
    scan = S.escanear(url, capturas=carpeta)
    (carpeta / "escaneo.json").write_text(json.dumps(scan, ensure_ascii=False, indent=1), encoding="utf-8")
    previos = sorted(p for p in (INFORMES / nombre).glob("*/escaneo.json") if p.parent != carpeta)
    if previos:
        diff = A.diferencias(json.loads(previos[-1].read_text(encoding="utf-8")), scan)
        diff["comparado_con"] = previos[-1].parent.name
        (carpeta / "diferencias.json").write_text(json.dumps(diff, ensure_ascii=False, indent=1), encoding="utf-8")
    for l in ("es", "en"):
        h = I.html_informe(scan, l, carpeta / "banner.png")
        I.pdf(h, carpeta / f"informe_{l}.pdf")
    return carpeta


def prospectar(lista: Path, lang: str) -> list[Path]:
    out = []
    for linea in lista.read_text(encoding="utf-8").splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        negocio, _, url = linea.partition("|") if "|" in linea else (urlsplit(linea.strip()).hostname, "", linea.strip())
        url = url.strip()
        carpeta = INFORMES / "prospeccion" / _slug(negocio)
        scan = S.escanear(url, ["sin_interaccion"], capturas=carpeta)
        I.pdf(I.html_prospeccion(scan, lang, negocio.strip(), carpeta / "banner.png"), carpeta / f"{_slug(negocio)}_{lang}.pdf")
        out.append(carpeta)
    return out


def main():
    ap = argparse.ArgumentParser(prog="consent_check")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("escanear")
    e.add_argument("url")
    e.add_argument("--nombre")
    e.add_argument("--lang", default="es")
    p = sub.add_parser("prospectar")
    p.add_argument("lista", type=Path)
    p.add_argument("--lang", default="es")
    a = ap.parse_args()
    if a.cmd == "escanear":
        print(escanear(a.url, a.nombre, a.lang))
    else:
        print("\n".join(map(str, prospectar(a.lista, a.lang))))


if __name__ == "__main__":
    main()
