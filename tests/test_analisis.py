from consent_check import analisis as A
from consent_check import firmas as F


def esc(peticiones=(), cookies_antes=(), cookies_despues=None, consent_antes=(), consent_despues=None, botones=None, clic=None, no_vender=True):
    return {"url": "https://tienda.example/", "peticiones": [{"url": u, "fase": f, "tipo": "script"} for u, f in peticiones],
            "cookies_antes": [{"nombre": n, "dominio": ".tienda.example"} for n in cookies_antes],
            "cookies_despues": None if cookies_despues is None else [{"nombre": n, "dominio": ".tienda.example"} for n in cookies_despues],
            "consent_antes": list(consent_antes), "consent_despues": consent_despues, "cmp": None,
            "botones": botones or {}, "clic": clic, "enlace_no_vender": no_vender, "localstorage": []}


BOT_OK = {"aceptar": {"texto": "Aceptar todo", "area": 4000, "alto": 44, "fuente": 16, "fondo": "rgb(91, 63, 140)"},
          "rechazar": {"texto": "Rechazar todo", "area": 4100, "alto": 44, "fuente": 16, "fondo": "rgb(91, 63, 140)"}}


def test_clasifica_urls_y_cookies():
    assert F.proveedor_de_url("https://connect.facebook.net/en_US/fbevents.js")["id"] == "meta"
    assert F.proveedor_de_url("https://www.facebook.com/tr/?id=1&ev=PageView")["id"] == "meta"
    assert F.proveedor_de_url("https://www.facebook.com/somepage") is None
    assert F.proveedor_de_url("https://region1.google-analytics.com/g/collect?v=2")["id"] == "google_analytics"
    assert F.proveedor_de_url("https://www.google.com/pagead/1p-user-list/1")["id"] == "google_ads"
    assert F.proveedor_de_url("https://analytics.tiktok.com/i18n/pixel/events.js")["id"] == "tiktok"
    assert F.proveedor_de_url("https://evil-googletagmanager.com/x") is None
    assert F.proveedor_de_cookie("_ga_ABC123")["id"] == "google_analytics"
    assert F.proveedor_de_cookie("_fbp")["id"] == "meta"
    assert F.proveedor_de_cookie("PHPSESSID") is None


def test_tercero():
    assert F.es_tercero("https://connect.facebook.net/x.js", "https://tienda.example/")
    assert not F.es_tercero("https://cdn.tienda.example/x.js", "https://www.tienda.example/")


def test_parametros_de_consent_mode_de_google():
    g = F.consentimiento_google("https://region1.google-analytics.com/g/collect?v=2&gcs=G100&gcd=13l3l3l3l1")
    assert g["ad_storage"] == "denied" and g["analytics_storage"] == "denied" and g["gcd"] == "13l3l3l3l1"
    assert F.consentimiento_google("https://example.com/?a=1") is None


def test_sitio_malo_da_los_hallazgos_esperados():
    scan = {"url": "x", "escenarios": {
        "sin_interaccion": esc([("https://www.googletagmanager.com/gtag/js?id=G-1", "antes"), ("https://connect.facebook.net/en_US/fbevents.js", "antes")],
                               ["_ga"], consent_antes=[{"accion": "default", "valores": {"ad_storage": "granted", "analytics_storage": "granted"}}],
                               botones={"aceptar": BOT_OK["aceptar"]}, no_vender=False),
        "rechazar": esc([("https://connect.facebook.net/en_US/fbevents.js", "antes")], clic={"pulsado": "x", "primera_capa": False}),
        "gpc_aceptar": esc([("https://analytics.tiktok.com/i18n/pixel/events.js", "despues")], clic={"pulsado": "x", "primera_capa": True}),
    }}
    ids = [h["id"] for h in A.hallazgos(scan)]
    assert set(ids) == {"antes", "capa", "cm_concedido", "cm_v2", "rechazo", "gpc", "no_vender"}
    assert ids[0] in ("antes", "capa", "cm_concedido", "rechazo", "gpc")   # las de gravedad alta primero


def test_sitio_bien_hecho_sin_hallazgos():
    ok = {"accion": "default", "valores": {k: "denied" for k in A.V2}}
    scan = {"url": "x", "escenarios": {
        "sin_interaccion": esc(consent_antes=[ok], botones=BOT_OK),
        "rechazar": esc(consent_antes=[ok], clic={"pulsado": "Rechazar todo", "primera_capa": True}),
        "gpc_aceptar": esc([("https://www.googletagmanager.com/gtag/js?id=G-1", "despues")], clic={"pulsado": "Aceptar todo", "primera_capa": True}),
    }}
    assert A.hallazgos(scan) == []   # con GPC solo carga analítica: correcto


def test_botones_desiguales():
    b = {"aceptar": {"area": 6000, "fuente": 18, "fondo": "rgb(0, 0, 0)"}, "rechazar": {"area": 900, "fuente": 12, "fondo": "rgba(0, 0, 0, 0)"}}
    ok, det = A.botones_iguales(b)
    assert not ok and "distinto" in det
    assert A.botones_iguales(BOT_OK)[0]


def test_cookies_despues_solo_cuentan_las_nuevas():
    e = esc(cookies_antes=["_ga"], cookies_despues=["_ga", "_fbp"], clic={"pulsado": "a", "primera_capa": True})
    assert set(A.proveedores(e, "despues")) == {"meta"}


def test_diferencias_entre_fechas():
    a = {"url": "x", "escenarios": {"sin_interaccion": esc([("https://connect.facebook.net/x.js", "antes")], botones=BOT_OK)}}
    b = {"url": "x", "escenarios": {"sin_interaccion": esc([("https://analytics.tiktok.com/x.js", "antes")], botones=BOT_OK)}}
    d = A.diferencias(a, b)
    assert d["escenarios"]["sin_interaccion"] == {"nuevos": ["tiktok"], "desaparecidos": ["meta"]}
