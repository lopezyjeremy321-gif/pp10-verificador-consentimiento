"""Visita una página como un visitante, en varios escenarios, y registra lo que pasa (pasivo: no envía formularios
ni recorre el sitio; solo pulsa los botones del banner de cookies).
Escenarios: sin_interaccion, rechazar, aceptar, gpc_sin_interaccion, gpc_aceptar (GPC = Global Privacy Control)."""
from __future__ import annotations

import re
import time
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

from . import firmas as F

ESPERA = 4.0   # s tras cargar y tras cada clic
GPC_JS = "Object.defineProperty(Navigator.prototype, 'globalPrivacyControl', {get: () => true, configurable: true});"
ESCENARIOS = {"sin_interaccion": (False, None), "rechazar": (False, "rechazar"), "aceptar": (False, "aceptar"),
              "gpc_sin_interaccion": (True, None), "gpc_aceptar": (True, "aceptar")}

_JS_BOTONES = """(reTxt) => {
  const re = {aceptar: new RegExp(reTxt.aceptar, 'i'), rechazar: new RegExp(reTxt.rechazar, 'i'), config: new RegExp(reTxt.config, 'i')};
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && el.offsetParent !== null; };
  const out = {};
  for (const el of document.querySelectorAll('button, a, [role=button], input[type=button], input[type=submit]')) {
    if (!vis(el)) continue;
    const t = (el.innerText || el.value || el.getAttribute('aria-label') || '').trim();
    if (!t || t.length > 60) continue;
    for (const k of ['rechazar', 'aceptar', 'config']) {
      if (!out[k] && re[k].test(t)) {
        const r = el.getBoundingClientRect(), s = getComputedStyle(el);
        out[k] = {texto: t, area: Math.round(r.width * r.height), alto: Math.round(r.height), fuente: parseFloat(s.fontSize),
                  fondo: s.backgroundColor, color: s.color, borde: s.borderStyle !== 'none' && parseFloat(s.borderWidth) > 0,
                  selector: el.id ? '#' + CSS.escape(el.id) : null};
        break;
      }
    }
  }
  return out;
}"""


def _botones(page: Page) -> dict:
    return page.evaluate(_JS_BOTONES, F.base()["texto"])


def _consent_datalayer(page: Page) -> list:
    return page.evaluate("""() => (window.dataLayer || []).filter(e => e && e[0] === 'consent')
        .map(e => ({accion: e[1], valores: Object.assign({}, e[2])}))""")


def _clic(page: Page, cual: str, cmp: dict | None, botones: dict) -> dict:
    """Pulsa aceptar o rechazar. Si «rechazar» no está en la primera capa, abre la configuración y lo busca allí."""
    sel = (cmp or {}).get(cual)
    if sel and page.locator(sel).count() and page.locator(sel).first.is_visible():
        page.locator(sel).first.click()
        return {"pulsado": sel, "primera_capa": True}
    b = botones.get(cual)
    if b:
        page.get_by_role("button", name=b["texto"], exact=True).or_(page.get_by_text(b["texto"], exact=True)).first.click()
        return {"pulsado": b["texto"], "primera_capa": True}
    if cual == "rechazar" and botones.get("config"):
        page.get_by_text(botones["config"]["texto"], exact=True).first.click()
        time.sleep(0.8)
        b2 = _botones(page).get("rechazar")
        if b2:
            page.get_by_text(b2["texto"], exact=True).first.click()
            return {"pulsado": b2["texto"], "primera_capa": False}
    return {"pulsado": None, "primera_capa": False}


def escenario(browser, url: str, nombre: str, capturas: Path | None = None) -> dict:
    gpc, accion = ESCENARIOS[nombre]
    ctx = browser.new_context(locale="es-ES", viewport={"width": 1280, "height": 900},
                              extra_http_headers={"Sec-GPC": "1"} if gpc else None)
    if gpc:
        ctx.add_init_script(GPC_JS)
    page = ctx.new_page()
    fase = {"v": "antes"}
    peticiones = []
    page.on("request", lambda r: peticiones.append({"url": r.url, "fase": fase["v"], "tipo": r.resource_type}))
    page.goto(url, wait_until="load")
    time.sleep(ESPERA)
    botones = _botones(page)
    cmp = next((F.cmp_de_url(p["url"]) for p in peticiones if F.cmp_de_url(p["url"])), None)
    if not cmp:   # CMP autoalojado: se reconoce por sus botones
        for c in F.base()["cmp"]:
            if page.locator(c["aceptar"]).count():
                cmp = c
                break
    if capturas and nombre == "sin_interaccion":
        capturas.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(capturas / "banner.png"))
    cookies_antes = ctx.cookies()
    consent_antes = _consent_datalayer(page)
    clic = None
    if accion:
        fase["v"] = "despues"
        clic = _clic(page, accion, cmp, botones)
        time.sleep(ESPERA)
    texto = page.inner_text("body")
    res = {
        "escenario": nombre, "gpc": gpc, "url": url,
        "cmp": cmp["nombre"] if cmp else None, "botones": botones, "clic": clic,
        "peticiones": peticiones,
        "cookies_antes": [{"nombre": c["name"], "dominio": c["domain"]} for c in cookies_antes],
        "cookies_despues": [{"nombre": c["name"], "dominio": c["domain"]} for c in ctx.cookies()] if accion else None,
        "localstorage": page.evaluate("() => Object.keys(localStorage)"),
        "consent_antes": consent_antes, "consent_despues": _consent_datalayer(page) if accion else None,
        "enlace_no_vender": bool(re.search(F.base()["texto"]["no_vender"], texto, re.I)),
    }
    ctx.close()
    return res


def escanear(url: str, escenarios: list[str] | None = None, capturas: Path | None = None, headless: bool = True) -> dict:
    t0 = time.time()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        out = {n: escenario(b, url, n, capturas) for n in (escenarios or list(ESCENARIOS))}
        b.close()
    return {"url": url, "fecha": time.strftime("%Y-%m-%dT%H:%M:%S"), "segundos": round(time.time() - t0, 1), "escenarios": out}
