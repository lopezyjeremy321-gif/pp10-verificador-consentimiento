# AGENTS.md · PP10 Verificador de consentimiento (trackers antes de elegir, Consent Mode v2, GPC)

## Comandos (siempre con `.venv/Scripts/python.exe`; Playwright con `PLAYWRIGHT_BROWSERS_PATH=D:/ClaudeBrain/cache/ms-playwright`)
| Qué | Comando |
|---|---|
| Tienda demo (rota y corregida) | `python scripts/build_tienda.py` → `tienda/mala/`, `tienda/corregida/` |
| Escanear un sitio autorizado | `python -m consent_check escanear URL --nombre cliente` → `informes/<cliente>/<fecha>/` (JSON, PDF ES/EN, banner, diferencias con el escaneo anterior) |
| Escaneo gratis (prospección) | `python -m consent_check prospectar lista.txt --lang es` (líneas `Negocio|https://…`) → PDF de 2 páginas |
| Medición de los criterios | `python scripts/medir.py` → `verificacion/resultados.json` + `informes/ejemplo/` (falla si no se cumple un criterio) |
| Página del caso | `python scripts/video_demo.py`, `python scripts/build_site.py`, `python scripts/verify_site.py` |
| Pruebas | `python -m pytest -q tests` |
| Desplegar | `git push` a `main` (Vercel `pp10-verificador-consentimiento`, Root Directory `site`) |

Puertos: 4390–4399.

## Reglas
- **Pasivo**: visita como un visitante y solo pulsa botones del banner. No envía formularios, no recorre el sitio, no prueba contraseñas.
- **Autorización**: sitios de clientes solo con permiso escrito. El modo prospección (una visita a la portada, sin aceptar) solo se usa sobre listas aprobadas por Jeremy; en esta demo se probó solo con la tienda propia.
- No es asesoría legal ni de DPO; nunca "certificado" ni "garantizado".
- La demo usa los scripts reales de Google, Meta y TikTok con identificadores falsos, desde 127.0.0.1. En la copia publicada, la CSP bloquea todo script de terceros.
- Firmas en `consent_check/firmas.json`: añadir proveedores ahí, con su prueba en `tests/test_analisis.py`.
- Cifras del README y de la página solo desde `verificacion/resultados.json`.
