"""Mide el verificador contra la tienda demo (servida en 127.0.0.1:4391) y guarda verificacion/resultados.json.
También deja el informe de ejemplo (antes y después del arreglo) y la comparación entre las dos fechas.
Usa los scripts reales de Google, Meta y TikTok con identificadores falsos: es lo que haría un visitante."""
from __future__ import annotations

import functools
import json
import shutil
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from consent_check import analisis as A  # noqa: E402
from consent_check import escaner as S  # noqa: E402
from consent_check import informe as I  # noqa: E402

PORT = 4391
PIXELES = {"google_analytics", "meta", "tiktok"}


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir() -> ThreadingHTTPServer:
    raiz = ROOT / "verificacion" / "_servidor"
    if raiz.exists():
        shutil.rmtree(raiz)
    shutil.copytree(ROOT / "tienda", raiz / "tienda")
    shutil.copytree(ROOT / "web" / "fonts", raiz / "fonts")
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(raiz)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    srv = servir()
    ej = ROOT / "informes" / "ejemplo"
    if ej.exists():
        shutil.rmtree(ej)
    scans = {}
    for v in ("mala", "corregida"):
        carpeta = ej / v
        scans[v] = S.escanear(f"http://127.0.0.1:{PORT}/tienda/{v}/", capturas=carpeta)
        (carpeta / "escaneo.json").write_text(json.dumps(scans[v], ensure_ascii=False, indent=1), encoding="utf-8")
        for l in ("es", "en"):
            I.pdf(I.html_informe(scans[v], l, carpeta / "banner.png"), carpeta / f"informe_{l}.pdf")
    pros = ej / "prospeccion"
    sp = S.escanear(f"http://127.0.0.1:{PORT}/tienda/mala/", ["sin_interaccion"], capturas=pros)
    I.pdf(I.html_prospeccion(sp, "es", "Moda Guayacán (demo)", pros / "banner.png"), pros / "prospeccion_es.pdf")
    I.pdf(I.html_prospeccion(sp, "en", "Moda Guayacán (demo)", pros / "banner.png"), pros / "prospeccion_en.pdf")
    srv.shutdown()

    mala, buena = scans["mala"], scans["corregida"]
    m_pre = set(A.proveedores(mala["escenarios"]["sin_interaccion"], "antes"))
    b_pre = set(A.proveedores(buena["escenarios"]["sin_interaccion"], "antes"))
    pub_gpc = lambda s: sorted(k for k, v in A.proveedores(s["escenarios"]["gpc_aceptar"]).items() if v["categoria"] == "publicidad")  # noqa: E731
    hm, hb = A.hallazgos(mala), A.hallazgos(buena)
    diff = A.diferencias(mala, buena)
    (ej / "diferencias_mala_a_corregida.json").write_text(json.dumps(diff, ensure_ascii=False, indent=1), encoding="utf-8")
    out = {
        "criterios": {
            "mala_detecta_los_3_pixeles_antes_del_consentimiento": PIXELES <= m_pre,
            "mala_detecta_gpc_ignorado": any(h["id"] == "gpc" for h in hm),
            "corregida_0_terceros_de_marketing_antes": len(b_pre) == 0,
            "corregida_respeta_rechazo": not A.proveedores(buena["escenarios"]["rechazar"]),
            "corregida_respeta_gpc": pub_gpc(buena) == [],
            "corregida_carga_todo_al_aceptar": PIXELES <= set(A.proveedores(buena["escenarios"]["aceptar"], "despues")),
        },
        "mala": {"marketing_antes": sorted(m_pre), "hallazgos": [{"id": h["id"], "gravedad": h["gravedad"], "titulo": h["titulo"]} for h in hm],
                 "publicidad_con_gpc": pub_gpc(mala), "resumen": A.resumen(mala), "segundos": mala["segundos"]},
        "corregida": {"marketing_antes": sorted(b_pre), "hallazgos": [h["id"] for h in hb], "publicidad_con_gpc": pub_gpc(buena),
                      "resumen": A.resumen(buena), "segundos": buena["segundos"]},
        "recurrente": diff,
        "escenarios": list(S.ESCENARIOS),
        "proveedores_en_la_base": len(__import__("consent_check.firmas", fromlist=["base"]).base()["proveedores"]),
        "cmp_en_la_base": len(__import__("consent_check.firmas", fromlist=["base"]).base()["cmp"]),
        "nota": "Scripts reales de Google, Meta y TikTok con identificadores falsos, cargados desde 127.0.0.1.",
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["criterios"], ensure_ascii=False, indent=1))
    if not all(out["criterios"].values()):
        sys.exit("FALLO: no se cumple algún criterio de aceptación")


if __name__ == "__main__":
    main()
