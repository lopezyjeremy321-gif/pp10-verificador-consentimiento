"""Contraste WCAG de los pares de colores (web/site.css y tienda corregida)."""


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PAIRS = {
    "texto": ("#1b1310", "#fbf8f2"), "apagado": ("#5a463b", "#ffffff"), "apagado sobre masa": ("#5a463b", "#fbf8f2"), "enlace": ("#1f4fc4", "#fbf8f2"),
    "malo": ("#a3261d", "#ffffff"), "bueno": ("#1f6b3d", "#ffffff"), "héroe": ("#fbf8f2", "#1b1310"), "héroe apagado": ("#d9ccbb", "#1b1310"),
    "chip": ("#c9b2f2", "#1b1310"), "botón": ("#1b1310", "#c9b2f2"),
    "oscuro texto": ("#f6efe6", "#140e0b"), "oscuro apagado": ("#d4c6b6", "#1f1713"), "oscuro malo": ("#ffa79c", "#1f1713"),
    "oscuro bueno": ("#8fe0ac", "#1f1713"), "oscuro enlace": ("#a8bfff", "#1f1713"),
    "tienda texto": ("#2b1d14", "#fbf7f0"), "tienda botón": ("#ffffff", "#5b3f8c"), "tienda apagado": ("#6b4a33", "#ffffff"),
}


def test_contraste():
    bad = {k: round(ratio(a, b), 2) for k, (a, b) in PAIRS.items() if ratio(a, b) < 4.5}
    assert not bad, bad
