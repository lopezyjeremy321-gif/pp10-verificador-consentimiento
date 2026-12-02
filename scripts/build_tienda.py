"""Genera las dos versiones de la tienda demo "Moda Guayacán (demo)": tienda/mala/index.html y tienda/corregida/index.html.
El contenido es el mismo; cambian el banner y los scripts de marketing."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCTOS = [("Camisa de lino Guayacán", "Lino lavado, corte recto.", "59 €", "#6b4a33,#b98b5f"),
             ("Vestido Samaná", "Algodón orgánico, estampado de flor lila.", "89 €", "#5b3f8c,#b89ad8"),
             ("Pantalón Higüey", "Sarga ligera, tiro alto.", "69 €", "#2f6b3a,#8cbf7a"),
             ("Sombrero de cana", "Tejido a mano en Moca.", "45 €", "#8a6a2b,#e2c27a"),
             ("Sandalia Bayahíbe", "Piel curtida vegetal.", "75 €", "#7a3b2e,#d58b6e"),
             ("Bolso de guano", "Fibra de palma, forro de lino.", "55 €", "#3d4a5c,#93a6c2")]

BANNER = {
    "mala": """<div class="banner" id="banner" role="dialog" aria-labelledby="b-titulo">
<h2 id="b-titulo">🍪 Cookies</h2>
<p>Usamos cookies para mejorar tu experiencia. Al seguir navegando aceptas su uso.</p>
<div class="acciones"><button type="button" class="btn" id="b-aceptar">¡Aceptar y continuar!</button>
<button type="button" class="mini" id="b-config">configurar</button></div>
<div class="panel" id="b-panel" hidden><p>Puedes rechazar las cookies no necesarias.</p><button type="button" class="mini" id="b-rechazar">rechazar</button></div>
</div>""",
    "corregida": """<section class="banner" id="banner" aria-labelledby="b-titulo" hidden>
<h2 id="b-titulo" tabindex="-1">Tu privacidad</h2>
<p>Usamos cookies necesarias para que la tienda funcione. Con tu permiso, también medimos visitas (Google Analytics) y mostramos publicidad (Meta y TikTok). Puedes cambiarlo cuando quieras desde el pie de página.</p>
<p class="gpc" id="b-gpc" hidden>Tu navegador envía la señal GPC: no venderemos ni compartiremos tus datos para publicidad.</p>
<div class="acciones"><button type="button" class="btn igual" id="b-aceptar">Aceptar todo</button>
<button type="button" class="btn igual" id="b-rechazar">Rechazar todo</button>
<button type="button" class="btn borde" id="b-config" aria-expanded="false" aria-controls="b-panel">Elegir</button></div>
<div class="panel" id="b-panel" hidden><fieldset><legend>Elige qué permites</legend>
<label><input type="checkbox" checked disabled> Necesarias (carrito, idioma)</label>
<label><input type="checkbox" id="c-ana"> Medición de visitas (Google Analytics)</label>
<label><input type="checkbox" id="c-pub"> Publicidad (Meta, TikTok, Google Ads)</label></fieldset>
<button type="button" class="btn borde" id="b-guardar">Guardar elección</button></div>
</section>""",
}
SCRIPT = {"mala": '<script src="marketing.js"></script>', "corregida": '<script src="consentimiento.js"></script>'}
PIE = {"mala": "<p>© 2026 Moda Guayacán (demo) · Tienda inventada.</p>",
       "corregida": """<p>© 2026 Moda Guayacán (demo) · Tienda inventada.</p>
<p><button type="button" class="enlace" id="pie-preferencias">Preferencias de cookies</button> ·
<button type="button" class="enlace" id="pie-no-vender">No vender ni compartir mis datos personales</button></p>
<p id="pie-estado" role="status"></p>"""}
TITULO = {"mala": "versión con fallos", "corregida": "versión corregida"}


def page(v: str) -> str:
    prods = "".join(f'<li class="producto"><div class="foto f{k}" aria-hidden="true"></div>'
                    f'<h2>{n}</h2><p>{d}</p><p class="precio">{p}</p></li>' for k, (n, d, p, c) in enumerate(PRODUCTOS))
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Moda Guayacán (demo) · {TITULO[v]}</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="/tienda/comun/tienda.css">{SCRIPT[v]}</head>
<body><aside class="aviso-demo" aria-label="Aviso de demo"><p>Tienda inventada para demostrar el verificador de consentimiento · {TITULO[v]} · En esta copia publicada el navegador bloquea todos los scripts de terceros (CSP), así que nadie es rastreado; el escáner se prueba en local. · <a href="/es/">volver al caso</a></p></aside>
<header class="tienda"><a class="marca" href="./">Moda Guayacán</a><nav aria-label="Principal"><ul><li><a href="#novedades">Novedades</a></li><li><a href="#novedades">Mujer</a></li><li><a href="#novedades">Hombre</a></li></ul></nav></header>
<main><section class="portada"><h1>Lino, guano y flor de guayacán</h1><p>Ropa ligera hecha en el Caribe para el verano de Madrid.</p></section>
<h2 id="novedades" class="novedades">Novedades</h2>
<ul class="productos">{prods}</ul></main>
<footer class="tienda">{PIE[v]}</footer>
{BANNER[v]}
</body></html>
"""


def css_fotos() -> str:
    return "".join(f".f{k}{{background:linear-gradient(150deg,{c})}}" for k, (_, _, _, c) in enumerate(PRODUCTOS))


def main():
    css = ROOT / "tienda" / "comun" / "tienda.css"
    base = css.read_text(encoding="utf-8").split("/* fotos (generado) */")[0].rstrip()
    extra = ".novedades{text-align:center;padding:24px 0 0;font:700 1.6rem 'Libre Bodoni',serif;margin:0}"
    css.write_text(f"{base}\n/* fotos (generado) */\n{css_fotos()}\n{extra}\n", encoding="utf-8")
    for v in ("mala", "corregida"):
        (ROOT / "tienda" / v / "index.html").write_text(page(v), encoding="utf-8")
    print("tienda lista")


if __name__ == "__main__":
    main()
