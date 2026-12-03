"""Genera site/: caso en inglés (/) y español (/es/), las dos tiendas demo (/tienda/mala/, /tienda/corregida/) y los
informes de ejemplo (/informes/). Las cifras salen de verificacion/resultados.json. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from consent_check import firmas as F  # noqa: E402

SITE = ROOT / "site"
URL = "https://pp10-verificador-consentimiento.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp10-verificador-consentimiento"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
NOMBRES = {p["id"]: p["nombre"] for p in F.base()["proveedores"]}

T = {
    "en": {
        "path": "/", "other": "/es/", "other_label": "Español",
        "title": "Cookie consent checker: trackers before consent, Consent Mode v2, GPC · PP10",
        "desc": "A free consent scan that shows whether Google, Meta and TikTok fire before the visitor chooses, whether “reject” and the GPC signal are respected, and a fixed-price fix with Google Tag Manager and Consent Mode v2.",
        "skip": "Skip to content", "tag": "PP10 · Consent checker", "chip": "GDPR · ePrivacy · CPRA · Consent Mode v2 · GPC",
        "h1": "Your cookie banner says “we respect your choice”. Does it?",
        "hero": "For online stores in the EU and in US states with privacy laws: a free scan visits your site as a visitor in five scenarios and shows which trackers fire before anyone clicks. If something is wrong, I fix it: Google Tag Manager, Consent Mode v2 and your consent manager, tested again in the same five scenarios.",
        "cta": "Ask for a free scan of your store",
        "res_h": "Measured on a demo store, broken and fixed",
        "res_p": "“Moda Guayacán (demo)” is an invented fashion store with two versions: one built the way many stores are (pixels in the page HTML, “Accept” only, Consent Mode granted by default) and one fixed. The scanner ran against the real Google, Meta and TikTok scripts with fake IDs. Figures from verificacion/resultados.json.",
        "stats": ["marketing trackers before any choice: broken → fixed", "findings: broken → fixed", "advertising pixels with the GPC signal on: broken → fixed", "acceptance criteria met"],
        "tbl": "What loaded in each scenario", "th": ["Scenario", "Broken store", "Fixed store"],
        "esc": {"sin_interaccion": "Banner untouched", "rechazar": "Visitor clicks “Reject”", "aceptar": "Visitor clicks “Accept”", "gpc_sin_interaccion": "GPC on, banner untouched", "gpc_aceptar": "GPC on, visitor accepts"},
        "antes": "before", "despues": "after the click", "nada": "nothing",
        "ban_h": "What the visitor sees", "ban_mal": "Broken: “Accept” in big letters, “reject” hidden behind a tiny “configure” link.", "ban_bien": "Fixed: “Accept all” and “Reject all” the same size, “Choose” for details, GPC notice when the browser sends it.",
        "find_h": "What the report found on the broken store", "fix": "Fix",
        "grav": {"alta": "High", "media": "Medium", "baja": "Low"},
        "dl_h": "Sample reports", "dl": [("informes/mala/informe_en.pdf", "Full report, broken store (PDF)"), ("informes/corregida/informe_en.pdf", "Full report, fixed store (PDF)"),
                                      ("informes/prospeccion/prospeccion_en.pdf", "2-page free scan (PDF)"), ("tienda/mala/", "Broken store"), ("tienda/corregida/", "Fixed store"), ("media/demo.mp4", "70-second video (no sound, text on screen)")],
        "how_h": "How it works",
        "steps": ["A headless browser opens your page as a visitor would, five times: banner untouched, reject, accept, and twice with the Global Privacy Control signal on.",
                  "Every request to a third party and every cookie is matched against a signature list of {n} advertising and analytics providers; {c} consent managers are recognized.",
                  "It reads Consent Mode from the page (default and update, the four v2 signals) and from Google’s own gcs parameter.",
                  "It checks that “Reject” is on the first layer with the same weight as “Accept”, and that a “Do Not Sell or Share” link exists for US states that require it.",
                  "You get a report in English and Spanish with evidence and the exact fix. The monthly re-scan compares with the previous one and flags new trackers."],
        "price_h": "Price", "price": "The scan is free. Fixing it (Google Tag Manager, Consent Mode v2, your consent manager, Meta and TikTok tags with consent conditions, retest in five scenarios): US$600–1,500 depending on the number of tags and sites.",
        "who_h": "Who it is for", "who": "The e-commerce manager of a fashion store in Madrid who installed a cookie banner two years ago and has never checked whether Meta still fires before the click.",
        "note_h": "What this is not",
        "notes": ["Not legal advice and not a DPO service. It shows what a browser sees; what the law requires in your case is for your lawyer or DPO.",
                  "Passive: it only visits public pages as a visitor and clicks the banner buttons. Client sites are scanned with written permission.",
                  "The store, products and IDs are invented. In this hosted copy the browser blocks every third-party script (Content Security Policy), so nobody is tracked here; the scanner runs locally."],
        "limits_h": "What isn't solved yet",
        "limits": ["Banners inside iframes or shadow DOM from unknown consent managers may need a site-specific selector.",
                   "It checks the home page per run; checkout and account pages need their own URLs.",
                   "Server-side tagging (sGTM) is invisible to a browser scan: those cases need access to the tag server."],
        "docs": "<a href=\"{r}\">Code on GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "book": "Book 15 minutes",
    },
    "es": {
        "path": "/es/", "other": "/", "other_label": "English",
        "title": "Verificador de consentimiento y cookies: trackers antes de elegir, Consent Mode v2, GPC · PP10",
        "desc": "Un escaneo gratuito que muestra si Google, Meta y TikTok se disparan antes de que el visitante elija, si se respetan «rechazar» y la señal GPC, y la corrección a precio cerrado con Google Tag Manager y Consent Mode v2.",
        "skip": "Saltar al contenido", "tag": "PP10 · Verificador de consentimiento", "chip": "RGPD · LSSI · CPRA · Consent Mode v2 · GPC",
        "h1": "Tu banner de cookies dice «respetamos tu elección». ¿Es verdad?",
        "hero": "Para tiendas online de la UE y de estados de EE. UU. con ley de privacidad: un escaneo gratuito visita tu sitio como un visitante, en cinco escenarios, y muestra qué trackers se disparan antes de que nadie haga clic. Si algo falla, lo arreglo: Google Tag Manager, Consent Mode v2 y tu gestor de consentimiento, probado otra vez en los mismos cinco escenarios.",
        "cta": "Pide un escaneo gratis de tu tienda",
        "res_h": "Medido en una tienda demo, rota y corregida",
        "res_p": "«Moda Guayacán (demo)» es una tienda de moda inventada con dos versiones: una hecha como muchas tiendas (píxeles en el HTML, solo «Aceptar», Consent Mode concedido por defecto) y otra corregida. El escáner usó los scripts reales de Google, Meta y TikTok con identificadores falsos. Cifras de verificacion/resultados.json.",
        "stats": ["trackers de marketing antes de elegir: rota → corregida", "hallazgos: rota → corregida", "píxeles de publicidad con la señal GPC: rota → corregida", "criterios de aceptación cumplidos"],
        "tbl": "Qué cargó en cada escenario", "th": ["Escenario", "Tienda rota", "Tienda corregida"],
        "esc": {"sin_interaccion": "Sin tocar el banner", "rechazar": "El visitante pulsa «Rechazar»", "aceptar": "El visitante pulsa «Aceptar»", "gpc_sin_interaccion": "Con GPC, sin tocar el banner", "gpc_aceptar": "Con GPC, el visitante acepta"},
        "antes": "antes", "despues": "tras el clic", "nada": "nada",
        "ban_h": "Lo que ve el visitante", "ban_mal": "Rota: «Aceptar» en grande y el «rechazar» escondido tras un «configurar» diminuto.", "ban_bien": "Corregida: «Aceptar todo» y «Rechazar todo» del mismo tamaño, «Elegir» para el detalle y aviso de GPC si el navegador lo envía.",
        "find_h": "Lo que encontró el informe en la tienda rota", "fix": "Arreglo",
        "grav": {"alta": "Alta", "media": "Media", "baja": "Baja"},
        "dl_h": "Informes de ejemplo", "dl": [("informes/mala/informe_es.pdf", "Informe completo, tienda rota (PDF)"), ("informes/corregida/informe_es.pdf", "Informe completo, tienda corregida (PDF)"),
                                           ("informes/prospeccion/prospeccion_es.pdf", "Escaneo gratis de 2 páginas (PDF)"), ("tienda/mala/", "Tienda rota"), ("tienda/corregida/", "Tienda corregida"), ("media/demo.mp4", "Video de 70 segundos (sin sonido, con texto)")],
        "how_h": "Cómo funciona",
        "steps": ["Un navegador sin pantalla abre tu página como lo haría un visitante, cinco veces: sin tocar el banner, rechazando, aceptando, y dos veces con la señal Global Privacy Control activada.",
                  "Cada petición a terceros y cada cookie se compara con una base de firmas de {n} proveedores de publicidad y analítica; reconoce {c} gestores de consentimiento.",
                  "Lee Consent Mode en la página (default y update, las cuatro señales v2) y en el parámetro gcs de las peticiones de Google.",
                  "Comprueba que «Rechazar» está en la primera capa con el mismo peso que «Aceptar», y que existe el enlace «No vender ni compartir» que piden algunos estados de EE. UU.",
                  "Recibes un informe en español e inglés con evidencia y el arreglo exacto. El escaneo mensual compara con el anterior y avisa de trackers nuevos."],
        "price_h": "Precio", "price": "El escaneo es gratis. La corrección (Google Tag Manager, Consent Mode v2, tu gestor de consentimiento, etiquetas de Meta y TikTok con condición de consentimiento y nueva prueba en los cinco escenarios): US$600–1.500 según el número de etiquetas y sitios.",
        "who_h": "Para quién es", "who": "La responsable de e-commerce de una tienda de moda en Madrid que instaló un banner de cookies hace dos años y nunca ha comprobado si Meta sigue disparándose antes del clic.",
        "note_h": "Lo que esto no es",
        "notes": ["No es asesoría legal ni servicio de DPO. Muestra lo que ve un navegador; lo que la ley exige en tu caso lo dicen tu abogado o tu DPO.",
                  "Pasivo: solo visita páginas públicas como un visitante y pulsa los botones del banner. Los sitios de clientes se escanean con permiso escrito.",
                  "La tienda, los productos y los identificadores son inventados. En esta copia publicada el navegador bloquea todos los scripts de terceros (Content Security Policy), así que aquí nadie es rastreado; el escáner se ejecuta en local."],
        "limits_h": "Lo que todavía no está resuelto",
        "limits": ["Los banners dentro de iframes o shadow DOM de gestores desconocidos pueden necesitar un selector propio del sitio.",
                   "Revisa la portada en cada pasada; el pago y la cuenta necesitan sus propias URL.",
                   "El etiquetado del lado del servidor (sGTM) no se ve desde el navegador: esos casos necesitan acceso al servidor de etiquetas."],
        "docs": "<a href=\"{r}\">Código en GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "book": "Agenda 15 minutos",
    },
}


def nombres(ids: list[str], t: dict) -> str:
    return ", ".join(NOMBRES.get(i, i) for i in ids) if ids else t["nada"]


def celda(r: dict, t: dict, buena: bool) -> str:
    antes = f"<b>{t['antes']}:</b> " + E(nombres(r["antes"], t))
    desp = f"<br><b>{t['despues']}:</b> " + E(nombres(r["despues"], t)) if r["despues"] is not None else ""
    malo = bool(r["antes"]) or (r["despues"] and not buena)
    return f'<td class="{"mal" if r["antes"] else "bien"}">{antes}{desp}</td>'


def page(lang: str, res: dict, hall: list[dict]) -> str:
    t = T[lang]
    m, b = res["mala"], res["corregida"]
    crit = res["criterios"]
    stats = [f"{len(m['marketing_antes'])} → {len(b['marketing_antes'])}", f"{len(m['hallazgos'])} → {len(b['hallazgos'])}",
             f"{len(m['publicidad_con_gpc'])} → {len(b['publicidad_con_gpc'])}", f"{sum(crit.values())} / {len(crit)}"]
    st = "".join(f'<div class="stat"><b>{E(a)}</b><span>{E(l)}</span></div>' for a, l in zip(stats, t["stats"]))
    filas = "".join(f'<tr><th scope="row">{t["esc"][n]}</th>{celda(m["resumen"][n], t, False)}{celda(b["resumen"][n], t, True)}</tr>' for n in res["escenarios"])
    hs = "".join(f'<li class="{h["gravedad"]}"><span class="g">{t["grav"][h["gravedad"]]}</span><h3>{E(h["titulo"][lang])}</h3><p><b>{t["fix"]}:</b> {E(h["arreglo"][lang])}</p></li>' for h in hall)
    dl = "".join(f'<li><a href="/{u}">{E(l)}</a></li>' for u, l in t["dl"])
    steps = "".join(f"<li>{E(x.format(n=res['proveedores_en_la_base'], c=res['cmp_en_la_base']))}</li>" for x in t["steps"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": ["EU", "US"],
          "availableLanguage": ["en", "es"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}, "url": URL + t["path"]}
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}">
<link rel="canonical" href="{URL}{t["path"]}"><link rel="alternate" hreflang="en" href="{URL}/"><link rel="alternate" hreflang="es" href="{URL}/es/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:type" content="website">
<meta property="og:url" content="{URL}{t["path"]}"><meta property="og:image" content="{URL}/media/banner-mala.png"><meta name="theme-color" content="#1b1310">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/Epilogue-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag"><span class="sello" aria-hidden="true"></span>{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["other_label"]}</a></div>
<div class="hero"><span class="chip">{t["chip"]}</span><h1>{t["h1"]}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="mailto:{MAIL}?subject={"Free%20consent%20scan" if lang == "en" else "Escaneo%20de%20consentimiento"}">{t["cta"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-res"><h2 id="h-res">{t["res_h"]}</h2><p class="lead">{E(t["res_p"])}</p><div class="stats">{st}</div>
<div class="scroll"><table><caption>{t["tbl"]}</caption><thead><tr>{"".join(f'<th scope="col">{x}</th>' for x in t["th"])}</tr></thead><tbody>{filas}</tbody></table></div></section>
<section aria-labelledby="h-ban"><h2 id="h-ban">{t["ban_h"]}</h2><div class="par">
<figure><img src="/media/banner-mala.png" width="1280" height="900" alt="" loading="lazy"><figcaption>{E(t["ban_mal"])}</figcaption></figure>
<figure><img src="/media/banner-corregida.png" width="1280" height="900" alt="" loading="lazy"><figcaption>{E(t["ban_bien"])}</figcaption></figure></div></section>
<section aria-labelledby="h-find"><h2 id="h-find">{t["find_h"]}</h2><ul class="hall">{hs}</ul>
<h3 class="h-sub">{t["dl_h"]}</h3><ul class="descargas">{dl}</ul></section>
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol class="steps">{steps}</ol>
<h3 class="h-sub">{t["who_h"]}</h3><p>{E(t["who"])}</p></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><p>{E(t["price"])}</p><p><a class="cta" href="{CAL}">{t["book"]}</a></p></section>
<section aria-labelledby="h-note"><h2 id="h-note">{t["note_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["notes"])}</ul>
<h3 class="h-sub">{t["limits_h"]}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in t["limits"])}</ul><p>{t["docs"].format(r=REPO)}</p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a></p></footer></body></html>
"""


def main():
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    ej = ROOT / "informes" / "ejemplo"
    hall = json.loads((ej / "mala" / "escaneo.json").read_text(encoding="utf-8"))
    from consent_check import analisis as A
    hall = A.hallazgos(hall)
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "es").mkdir(parents=True)
    shutil.copytree(ROOT / "tienda", SITE / "tienda")
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    (SITE / "media").mkdir()
    for v in ("mala", "corregida"):
        shutil.copy(ej / v / "banner.png", SITE / "media" / f"banner-{v}.png")
        (SITE / "informes" / v).mkdir(parents=True)
        for l in ("es", "en"):
            shutil.copy(ej / v / f"informe_{l}.pdf", SITE / "informes" / v / f"informe_{l}.pdf")
    (SITE / "informes" / "prospeccion").mkdir()
    for l in ("es", "en"):
        shutil.copy(ej / "prospeccion" / f"prospeccion_{l}.pdf", SITE / "informes" / "prospeccion" / f"prospeccion_{l}.pdf")
    if (ROOT / "web" / "demo.mp4").exists():
        shutil.copy(ROOT / "web" / "demo.mp4", SITE / "media" / "demo.mp4")
    (SITE / "index.html").write_text(page("en", res, hall), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es", res, hall), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /tienda/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/")) + "</urlset>\n", encoding="utf-8")
    m, b = res["mala"], res["corregida"]
    (SITE / "llms.txt").write_text(f"""# PP10 · Cookie consent checker (trackers before consent, Consent Mode v2, GPC)
> {T["en"]["desc"]}

- Demo store, broken vs fixed: marketing trackers before consent {len(m["marketing_antes"])} → {len(b["marketing_antes"])}; findings {len(m["hallazgos"])} → {len(b["hallazgos"])}.
- Five scenarios: untouched, reject, accept, GPC untouched, GPC accept. {res["proveedores_en_la_base"]} provider signatures, {res["cmp_en_la_base"]} consent managers.
- Passive; not legal advice. Contact: {MAIL} · Code: {REPO}
""", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
