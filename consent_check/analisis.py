"""De los datos crudos del escaneo a hallazgos con evidencia y arreglo (lógica pura, probada en tests/)."""
from __future__ import annotations

import re

from . import firmas as F

V2 = ("ad_storage", "analytics_storage", "ad_user_data", "ad_personalization")


def proveedores(esc: dict, fase: str | None = None, sitio: str | None = None) -> dict[str, dict]:
    """Proveedores vistos en peticiones (de la fase pedida) y en cookies. fase: "antes", "despues" o None (todo)."""
    out: dict[str, dict] = {}
    sitio = sitio or esc["url"]
    for p in esc["peticiones"]:
        if fase and p["fase"] != fase:
            continue
        if not F.es_tercero(p["url"], sitio):
            continue
        prov = F.proveedor_de_url(p["url"])
        if prov:
            d = out.setdefault(prov["id"], {"nombre": prov["nombre"], "categoria": prov["categoria"], "peticiones": [], "cookies": []})
            d["peticiones"].append(p["url"][:160])
    cookies = esc["cookies_antes"] if fase == "antes" else (esc["cookies_despues"] or esc["cookies_antes"])
    if fase == "despues" and esc["cookies_despues"] is not None:
        previas = {(c["nombre"], c["dominio"]) for c in esc["cookies_antes"]}
        cookies = [c for c in esc["cookies_despues"] if (c["nombre"], c["dominio"]) not in previas]
    for c in cookies or []:
        prov = F.proveedor_de_cookie(c["nombre"])
        if prov:
            d = out.setdefault(prov["id"], {"nombre": prov["nombre"], "categoria": prov["categoria"], "peticiones": [], "cookies": []})
            d["cookies"].append(c["nombre"])
    return out


def consent_mode(esc: dict) -> dict:
    """Estado de Consent Mode según el dataLayer y los parámetros gcs de las peticiones a Google."""
    def ultimo(lista, accion):
        vals = [e["valores"] for e in (lista or []) if e["accion"] == accion]
        return vals[-1] if vals else None
    default = ultimo(esc["consent_antes"], "default")
    update = ultimo(esc.get("consent_despues"), "update")
    gcs = [F.consentimiento_google(p["url"]) for p in esc["peticiones"]]
    return {"default": default, "update": update, "faltan_v2": [k for k in V2 if default is not None and k not in default],
            "default_concedido": [k for k in V2 if default and default.get(k) == "granted"],
            "gcs": sorted({g["gcs"] for g in gcs if g and g.get("gcs")})}


def botones_iguales(b: dict) -> tuple[bool, str]:
    a, r = b.get("aceptar"), b.get("rechazar")
    if not a or not r:
        return False, "falta uno de los dos botones en la primera capa"
    area = min(a["area"], r["area"]) / max(a["area"], r["area"])
    fuente = min(a["fuente"], r["fuente"]) / max(a["fuente"], r["fuente"])
    relleno = lambda x: not re.match(r"rgba\(0, 0, 0, 0\)|transparent", x["fondo"])  # noqa: E731
    if area < 0.6 or fuente < 0.85 or relleno(a) != relleno(r):
        return False, f"área {area:.0%}, letra {fuente:.0%}, {'mismo' if relleno(a) == relleno(r) else 'distinto'} estilo"
    return True, f"área {area:.0%}, letra {fuente:.0%}"


TEXTOS = {
    "antes": {"es": "Trackers de marketing antes de cualquier elección", "en": "Marketing trackers before any choice"},
    "rechazo": {"es": "Después de «rechazar» siguen los trackers", "en": "Trackers still present after “reject”"},
    "capa": {"es": "No hay «Rechazar» en la primera capa del banner", "en": "No “Reject” on the banner’s first layer"},
    "desigual": {"es": "«Aceptar» destaca más que «Rechazar»", "en": "“Accept” stands out more than “Reject”"},
    "cm_falta": {"es": "Consent Mode no está configurado", "en": "Consent Mode is not set up"},
    "cm_v2": {"es": "Consent Mode incompleto: faltan las señales v2", "en": "Consent Mode incomplete: v2 signals missing"},
    "cm_concedido": {"es": "Consent Mode concede por defecto", "en": "Consent Mode grants by default"},
    "gpc": {"es": "Se ignora la señal GPC del navegador", "en": "The browser’s GPC signal is ignored"},
    "no_vender": {"es": "Falta el enlace «No vender ni compartir mis datos»", "en": "No “Do Not Sell or Share” link"},
}
ARREGLOS = {
    "antes": {"es": "Cargar Google, Meta y TikTok solo desde el gestor de consentimiento (GTM con activadores de consentimiento o bloqueo del CMP), nunca en el HTML de la página.",
              "en": "Load Google, Meta and TikTok only through the consent manager (GTM consent triggers or CMP blocking), never directly in the page HTML."},
    "rechazo": {"es": "Que «rechazar» deje el Consent Mode en denied y que las etiquetas de Meta/TikTok tengan la condición de consentimiento de marketing.",
                "en": "Make “reject” keep Consent Mode denied and put a marketing-consent condition on the Meta/TikTok tags."},
    "capa": {"es": "Poner «Rechazar todo» junto a «Aceptar todo» en la primera pantalla del banner (lo exigen la AEPD y el CEPD).",
             "en": "Put “Reject all” next to “Accept all” on the banner’s first screen (required by the Spanish AEPD and the EDPB)."},
    "desigual": {"es": "Mismo tamaño, mismo estilo y misma visibilidad para aceptar y rechazar.", "en": "Same size, style and visibility for accept and reject."},
    "cm_falta": {"es": "Añadir gtag('consent','default',…) con las cuatro señales en denied antes de cualquier etiqueta de Google.",
                 "en": "Add gtag('consent','default',…) with the four signals denied before any Google tag."},
    "cm_v2": {"es": "Añadir ad_user_data y ad_personalization (obligatorias para usar audiencias de Google en el EEE desde marzo de 2024).",
              "en": "Add ad_user_data and ad_personalization (required for Google audience features in the EEA since March 2024)."},
    "cm_concedido": {"es": "Por defecto, las cuatro señales en denied; solo el clic del visitante las cambia a granted.",
                     "en": "Default all four signals to denied; only the visitor’s click changes them to granted."},
    "gpc": {"es": "Leer navigator.globalPrivacyControl y, si es true, dejar la publicidad denegada y no cargar Meta ni TikTok (California y otros estados lo exigen).",
            "en": "Read navigator.globalPrivacyControl and, when true, keep advertising denied and don’t load Meta or TikTok (required in California and other states)."},
    "no_vender": {"es": "Añadir en el pie un enlace «No vender ni compartir mis datos personales» que desactive la publicidad.",
                  "en": "Add a “Do Not Sell or Share My Personal Information” footer link that turns advertising off."},
}


def hallazgos(scan: dict) -> list[dict]:
    e = scan["escenarios"]
    out = []

    def add(clave, gravedad, evidencia):
        out.append({"id": clave, "gravedad": gravedad, "titulo": TEXTOS[clave], "arreglo": ARREGLOS[clave], "evidencia": evidencia})

    if "sin_interaccion" in e:
        s = e["sin_interaccion"]
        pre = proveedores(s, "antes")
        if pre:
            add("antes", "alta", {k: {"peticiones": len(v["peticiones"]), "cookies": v["cookies"]} for k, v in pre.items()})
        if not s["botones"].get("rechazar"):
            add("capa", "alta", {"botones_visibles": {k: v["texto"] for k, v in s["botones"].items()}})
        else:
            ok, det = botones_iguales(s["botones"])
            if not ok:
                add("desigual", "media", {"detalle": det})
        cm = consent_mode(s)
        if pre.get("google_analytics") or pre.get("google_ads") or cm["default"] is not None:
            if cm["default"] is None:
                add("cm_falta", "media", {"dataLayer": "sin gtag('consent','default')"})
            else:
                if cm["faltan_v2"]:
                    add("cm_v2", "media", {"faltan": cm["faltan_v2"]})
                if cm["default_concedido"]:
                    add("cm_concedido", "alta", {"concedidas_por_defecto": cm["default_concedido"]})
        if not s["enlace_no_vender"]:
            add("no_vender", "baja", {"texto_buscado": "Do Not Sell / No vender / Your Privacy Choices"})
    if "rechazar" in e:
        r = e["rechazar"]
        despues = {k: v for k, v in proveedores(r).items()}
        if despues:
            add("rechazo", "alta", {"proveedores": sorted(despues), "rechazo_en_primera_capa": (r["clic"] or {}).get("primera_capa")})
    if "gpc_aceptar" in e:
        pub = {k: v for k, v in proveedores(e["gpc_aceptar"]).items() if v["categoria"] == "publicidad"}
        if pub:
            add("gpc", "alta", {"publicidad_con_gpc": sorted(pub)})
    orden = {"alta": 0, "media": 1, "baja": 2}
    return sorted(out, key=lambda h: orden[h["gravedad"]])


def resumen(scan: dict) -> dict:
    """Tabla de proveedores por escenario: antes y después del clic."""
    tabla = {}
    for n, esc in scan["escenarios"].items():
        tabla[n] = {"antes": sorted(proveedores(esc, "antes")), "despues": sorted(proveedores(esc, "despues")) if esc["clic"] else None,
                    "marketing_antes": sorted(k for k, v in proveedores(esc, "antes").items()),
                    "cmp": esc["cmp"], "clic": esc["clic"]}
    return tabla


def diferencias(anterior: dict, actual: dict) -> dict:
    """Escaneo recurrente: qué proveedores aparecieron o desaparecieron por escenario, y hallazgos nuevos o resueltos."""
    ra, rb = resumen(anterior), resumen(actual)
    out = {"escenarios": {}}
    for n in rb:
        a = set(ra.get(n, {}).get("antes", [])) | set(ra.get(n, {}).get("despues") or [])
        b = set(rb[n]["antes"]) | set(rb[n]["despues"] or [])
        out["escenarios"][n] = {"nuevos": sorted(b - a), "desaparecidos": sorted(a - b)}
    ha, hb = {h["id"] for h in hallazgos(anterior)}, {h["id"] for h in hallazgos(actual)}
    out["hallazgos_nuevos"], out["hallazgos_resueltos"] = sorted(hb - ha), sorted(ha - hb)
    return out
