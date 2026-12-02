"""Informe EN/ES (HTML autónomo + PDF) con la tabla de proveedores por escenario, los hallazgos con evidencia y el arreglo.
Modo prospección: solo el escenario sin interacción y un PDF corto."""
from __future__ import annotations

import base64
import html
from pathlib import Path

from . import analisis as A
from . import firmas as F

E = html.escape
T = {
    "es": {"titulo": "Verificación de consentimiento", "fecha": "Fecha del escaneo", "sitio": "Sitio",
           "aviso": "Revisión técnica automática hecha como un visitante (sin enviar formularios). No es asesoría legal ni de DPO.",
           "res": "Resumen", "esc": "Qué cargó en cada escenario", "th": ["Escenario", "Antes de elegir", "Después del clic", "Clic"],
           "nom": {"sin_interaccion": "Sin tocar el banner", "rechazar": "Rechazar", "aceptar": "Aceptar", "gpc_sin_interaccion": "Con GPC, sin tocar", "gpc_aceptar": "Con GPC, aceptar"},
           "hall": "Hallazgos", "evid": "Evidencia", "arr": "Arreglo", "grav": {"alta": "Alta", "media": "Media", "baja": "Baja"},
           "ninguno": "ninguno", "sin_hallazgos": "Sin hallazgos: ningún tracker de marketing antes de elegir, «rechazar» se respeta y la señal GPC también.",
           "cmp": "Gestor de consentimiento detectado", "sin_cmp": "ninguno conocido (banner propio)", "banner": "Lo que ve un visitante al entrar",
           "n_hall": "{n} hallazgos ({a} de gravedad alta)", "prov": "Proveedores de marketing antes de elegir",
           "pie": "Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com",
           "pros_t": "Revisión rápida de cookies de la página de inicio", "pros_cta": "¿Quieres que lo corrijamos? Configuración de Google Tag Manager + Consent Mode v2 + tu gestor de consentimiento, probada en los cinco escenarios.",
           "pros_aviso": "Revisión automática y parcial de una sola página, visitada una vez como un visitante normal y sin aceptar cookies. No es una auditoría completa ni asesoría legal."},
    "en": {"titulo": "Consent verification", "fecha": "Scan date", "sitio": "Site",
           "aviso": "Automated technical review performed as a visitor (no forms submitted). Not legal or DPO advice.",
           "res": "Summary", "esc": "What loaded in each scenario", "th": ["Scenario", "Before any choice", "After the click", "Click"],
           "nom": {"sin_interaccion": "Banner untouched", "rechazar": "Reject", "aceptar": "Accept", "gpc_sin_interaccion": "With GPC, untouched", "gpc_aceptar": "With GPC, accept"},
           "hall": "Findings", "evid": "Evidence", "arr": "Fix", "grav": {"alta": "High", "media": "Medium", "baja": "Low"},
           "ninguno": "none", "sin_hallazgos": "No findings: no marketing tracker before a choice, “reject” is respected and so is the GPC signal.",
           "cmp": "Consent manager detected", "sin_cmp": "none known (custom banner)", "banner": "What a visitor sees on arrival",
           "n_hall": "{n} findings ({a} high severity)", "prov": "Marketing providers before any choice",
           "pie": "Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com",
           "pros_t": "Quick cookie check of the home page", "pros_cta": "Want it fixed? Google Tag Manager + Consent Mode v2 + your consent manager, set up and tested in all five scenarios.",
           "pros_aviso": "Automated, partial review of a single page, visited once as a normal visitor without accepting cookies. Not a full audit or legal advice."},
}
CSS = """
@page{size:A4;margin:16mm}
body{font:11pt/1.5 Karla,Segoe UI,Arial,sans-serif;color:#1f1a17;margin:0}
h1{font:700 22pt/1.1 Epilogue,Segoe UI,sans-serif;margin:0 0 4px}h2{font:700 14pt Epilogue,Segoe UI,sans-serif;margin:22px 0 8px;border-bottom:2px solid #1f1a17}
.meta{color:#5a4f47;margin:0}.aviso{background:#f3efe8;padding:8px 10px;border-left:4px solid #7a4cc2;font-size:9.5pt}
table{border-collapse:collapse;width:100%;font-size:9.5pt}th,td{border:1px solid #d7cfc3;padding:5px 7px;text-align:left;vertical-align:top}th{background:#f3efe8}
.h{border:1px solid #d7cfc3;border-radius:6px;padding:8px 12px;margin:10px 0;break-inside:avoid}
.g{display:inline-block;font-weight:700;font-size:8.5pt;padding:1px 8px;border-radius:99px;margin-right:6px}
.alta{background:#fde2e2;color:#8a1c1c}.media{background:#fdf0d8;color:#7a4a00}.baja{background:#e3eef9;color:#1d4f86}
code{font:9pt "Fira Code",Consolas,monospace;word-break:break-all}img{max-width:100%;border:1px solid #d7cfc3}
.cta{background:#1f1a17;color:#fff;padding:10px 12px;border-radius:6px}
"""


def _lista(xs, t):
    nombres = {p["id"]: p["nombre"] for p in F.base()["proveedores"]}
    return ", ".join(nombres.get(x, x) for x in xs) if xs else t["ninguno"]


def _evidencia(ev) -> str:
    """Evidencia legible: proveedor → peticiones y cookies; listas como texto."""
    if isinstance(ev, dict):
        partes = []
        for k, v in ev.items():
            if isinstance(v, dict):
                partes.append(f"{k}: " + ", ".join(f"{a}={', '.join(b) if isinstance(b, list) else b}" for a, b in v.items()))
            elif isinstance(v, list):
                partes.append(f"{k}: {', '.join(map(str, v))}")
            else:
                partes.append(f"{k}: {v}")
        return " · ".join(partes)
    return str(ev)


def _img(path: Path | None) -> str:
    if not path or not path.exists():
        return ""
    return f'<img alt="" src="data:image/png;base64,{base64.b64encode(path.read_bytes()).decode()}">'


def html_informe(scan: dict, lang: str, captura: Path | None = None) -> str:
    t = T[lang]
    hs = A.hallazgos(scan)
    res = A.resumen(scan)
    cmp = next((v["cmp"] for v in res.values() if v["cmp"]), None)
    filas = "".join(f"<tr><th scope='row'>{t['nom'][n]}</th><td>{E(_lista(r['antes'], t))}</td>"
                    f"<td>{E(_lista(r['despues'], t)) if r['despues'] is not None else '—'}</td>"
                    f"<td>{E((r['clic'] or {}).get('pulsado') or '—')}</td></tr>" for n, r in res.items())
    cards = "".join(f"<div class='h'><p><span class='g {h['gravedad']}'>{t['grav'][h['gravedad']]}</span><b>{E(h['titulo'][lang])}</b></p>"
                    f"<p><b>{t['evid']}:</b> <code>{E(_evidencia(h['evidencia']))}</code></p><p><b>{t['arr']}:</b> {E(h['arreglo'][lang])}</p></div>" for h in hs)
    altas = sum(1 for h in hs if h["gravedad"] == "alta")
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t['titulo']} · {E(scan['url'])}</title><style>{CSS}</style></head><body>
<h1>{t['titulo']}</h1><p class="meta">{t['sitio']}: <code>{E(scan['url'])}</code> · {t['fecha']}: {E(scan['fecha'])}</p>
<p class="aviso">{t['aviso']}</p>
<h2>{t['res']}</h2><p>{t['n_hall'].format(n=len(hs), a=altas) if hs else t['sin_hallazgos']}</p>
<p>{t['cmp']}: {E(cmp or t['sin_cmp'])}</p>
<h2>{t['esc']}</h2><table><thead><tr>{''.join(f'<th scope="col">{x}</th>' for x in t['th'])}</tr></thead><tbody>{filas}</tbody></table>
{f"<h2>{t['hall']}</h2>{cards}" if hs else ""}
{f"<h2>{t['banner']}</h2>{_img(captura)}" if captura else ""}
<p class="meta">{t['pie']}</p></body></html>"""


def html_prospeccion(scan: dict, lang: str, negocio: str, captura: Path | None = None) -> str:
    t = T[lang]
    s = scan["escenarios"]["sin_interaccion"]
    pre = A.proveedores(s, "antes")
    hs = [h for h in A.hallazgos(scan) if h["id"] in ("antes", "capa", "desigual", "cm_falta", "cm_v2", "cm_concedido")]
    filas = "".join(f"<tr><td>{E(v['nombre'])}</td><td>{E(v['categoria'])}</td><td>{len(v['peticiones'])}</td><td>{E(', '.join(v['cookies']) or '—')}</td></tr>"
                    for v in pre.values())
    cards = "".join(f"<div class='h'><p><span class='g {h['gravedad']}'>{t['grav'][h['gravedad']]}</span><b>{E(h['titulo'][lang])}</b></p>"
                    f"<p>{E(h['arreglo'][lang])}</p></div>" for h in hs)
    th = ["Proveedor", "Categoría", "Peticiones", "Cookies"] if lang == "es" else ["Provider", "Category", "Requests", "Cookies"]
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t['pros_t']} · {E(negocio)}</title><style>{CSS}</style></head><body>
<h1>{E(negocio)}</h1><p class="meta">{t['pros_t']} · <code>{E(scan['url'])}</code> · {E(scan['fecha'])}</p>
<p class="aviso">{t['pros_aviso']}</p>
<h2>{t['prov']}</h2>{f"<table><thead><tr>{''.join(f'<th scope=col>{x}</th>' for x in th)}</tr></thead><tbody>{filas}</tbody></table>" if pre else f"<p>{t['ninguno']}</p>"}
{cards}{_img(captura)}
<p class="cta">{t['pros_cta']}</p><p class="meta">{t['pie']}</p></body></html>"""


def pdf(html_text: str, destino: Path):
    from playwright.sync_api import sync_playwright
    destino.parent.mkdir(parents=True, exist_ok=True)
    tmp = destino.with_suffix(".html")
    tmp.write_text(html_text, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(tmp.resolve().as_uri())
        pg.pdf(path=str(destino), format="A4", print_background=True)
        b.close()
