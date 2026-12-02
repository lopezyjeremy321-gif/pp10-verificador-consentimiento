"""Clasificación de peticiones y cookies con la base de firmas (lógica pura, probada en tests/)."""
from __future__ import annotations

import fnmatch
import json
from functools import lru_cache
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

FIRMAS = Path(__file__).with_name("firmas.json")


@lru_cache(maxsize=1)
def base() -> dict:
    return json.loads(FIRMAS.read_text(encoding="utf-8"))


def _coincide(url: str, patron: str) -> bool:
    p = urlsplit(url)
    host, ruta = (p.hostname or "").lower(), p.path or "/"
    dom, _, pre = patron.partition("/")
    if not (host == dom or host.endswith("." + dom)):
        return False
    return not pre or ruta.lstrip("/").startswith(pre)


def proveedor_de_url(url: str) -> dict | None:
    for prov in base()["proveedores"]:
        if any(_coincide(url, d) for d in prov["dominios"]):
            return prov
    return None


def proveedor_de_cookie(nombre: str) -> dict | None:
    for prov in base()["proveedores"]:
        if any(fnmatch.fnmatchcase(nombre, pat) for pat in prov["cookies"]):
            return prov
    return None


def cmp_de_url(url: str) -> dict | None:
    for c in base()["cmp"]:
        if any(_coincide(url, d) for d in c["dominios"]):
            return c
    return None


def es_tercero(url: str, sitio: str) -> bool:
    h, s = (urlsplit(url).hostname or ""), (urlsplit(sitio).hostname or "")
    raiz = ".".join(s.split(".")[-2:])
    return bool(h) and not (h == s or h.endswith("." + raiz) or h == raiz)


def consentimiento_google(url: str) -> dict | None:
    """Lee los parámetros de Consent Mode que Google añade a sus peticiones: gcs (G1xy: x=ad_storage, y=analytics_storage)
    y gcd (v2). Devuelve None si la petición no los lleva."""
    q = parse_qs(urlsplit(url).query)
    gcs, gcd = (q.get("gcs") or [None])[0], (q.get("gcd") or [None])[0]
    if not gcs and not gcd:
        return None
    out = {"gcs": gcs, "gcd": gcd}
    if gcs and len(gcs) == 4 and gcs.startswith("G1"):
        out["ad_storage"] = "granted" if gcs[2] == "1" else "denied"
        out["analytics_storage"] = "granted" if gcs[3] == "1" else "denied"
    return out
