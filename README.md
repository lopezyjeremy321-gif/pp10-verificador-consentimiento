# Verificador de consentimiento y cookies (PP10) · trackers antes de elegir, Consent Mode v2 y GPC

Escáner que visita una tienda como un visitante, en cinco escenarios (sin tocar el banner, rechazar, aceptar y dos con la señal **Global Privacy Control**), y muestra qué trackers de marketing se disparan **antes de que el visitante elija**, si «rechazar» y GPC se respetan y cómo está configurado **Consent Mode v2**. El escaneo es gratis y sirve para vender la **corrección** (Google Tag Manager + Consent Mode v2 + gestor de consentimiento).

Página del caso: https://pp10-verificador-consentimiento.vercel.app/es/ · Inglés: https://pp10-verificador-consentimiento.vercel.app/ · [English README](README.en.md)

> **Es una demo.** «Moda Guayacán (demo)» es una tienda inventada; los identificadores de Google, Meta y TikTok son falsos. **No es asesoría legal ni de DPO.**

**Para quién:** la responsable de e-commerce de una tienda de moda en Madrid que instaló un banner de cookies hace dos años y nunca comprobó si Meta sigue disparándose antes del clic.

![Página del caso](docs/capturas/pagina-claro.png)

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Tienda rota | Tienda corregida |
|---|---|---|
| Trackers de marketing antes de elegir | **3** (Google Analytics, Meta, TikTok) | **0** |
| Hallazgos | 7 (5 de gravedad alta) | 0 |
| Píxeles de publicidad con GPC activado | 2 (Meta, TikTok) | 0 |
| «Rechazar» en la primera capa | no | sí, mismo tamaño que «Aceptar» |
| Consent Mode | concedido por defecto, faltan ad_user_data y ad_personalization | las 4 señales denegadas por defecto |
| Segundos por escaneo (5 escenarios) | 53,7 | 41,6 |

Criterios de aceptación: **6 / 6** (los 3 píxeles detectados antes del consentimiento, GPC ignorado detectado, 0 terceros de marketing antes de elegir en la corregida, rechazo y GPC respetados, todo carga al aceptar). Escaneo recurrente: la comparación «rota → corregida» marca 7 hallazgos resueltos. Página: axe (WCAG 2.2 AA) **0 violaciones** en EN, ES y la tienda corregida, claro y oscuro. Pruebas: 9.

La medición usa los **scripts reales** de Google, Meta y TikTok con identificadores falsos, desde 127.0.0.1. En la copia publicada en Vercel, la CSP bloquea todo script de terceros, así que nadie es rastreado.

## Uso
```
python -m consent_check escanear https://tu-tienda.example --nombre cliente
python -m consent_check prospectar lista.txt --lang es
```
Informes de ejemplo: [rota (PDF)](site/informes/mala/informe_es.pdf) · [corregida (PDF)](site/informes/corregida/informe_es.pdf) · [escaneo gratis de 2 páginas](site/informes/prospeccion/prospeccion_es.pdf).

Comandos y reglas: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md) · Pendientes: [PENDIENTES.md](PENDIENTES.md)

## Límites
- Pasivo: solo visita páginas públicas y pulsa los botones del banner. Sitios de clientes, con permiso escrito.
- No ve el etiquetado del lado del servidor (sGTM) ni banners dentro de iframes de gestores desconocidos.
- No es asesoría legal: muestra lo que ve un navegador.

## Licencia
Código MIT. Fuentes Epilogue, Karla, Fira Code y Libre Bodoni bajo SIL Open Font License.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
