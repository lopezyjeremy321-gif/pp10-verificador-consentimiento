# Decisiones · PP10

1. **Tienda demo propia con dos versiones** ("Moda Guayacán (demo)", inventada, en español para el mercado de Madrid). La rota reproduce lo que se ve en muchas tiendas: píxeles en el HTML, solo «Aceptar» en la primera capa, «rechazar» escondido y que no apaga nada, Consent Mode concedido por defecto y sin las señales v2, GPC ignorado y sin enlace «No vender».
2. **Scripts reales con identificadores falsos.** La medición carga gtag.js, fbevents.js y el píxel de TikTok de verdad (IDs `G-DEMO000000`, `000000000000000`, `CDEMO…`), desde 127.0.0.1. Así las firmas se prueban contra el comportamiento real de cada proveedor (cookies `_ga`, `_ttp`, peticiones a `facebook.com/tr`), no contra una imitación. No llega ningún dato a una cuenta real.
3. **En la copia publicada, la CSP bloquea todo script de terceros**: quien abra la tienda rota en Vercel no es rastreado. Lo dice la propia tienda y la página.
4. **Cinco escenarios**: sin tocar, rechazar, aceptar, GPC sin tocar y GPC aceptando. GPC se simula como lo envía un navegador: `navigator.globalPrivacyControl = true` y la cabecera `Sec-GPC: 1`.
5. **Consent Mode leído en dos sitios**: el `dataLayer` de la página (default y update, las cuatro señales v2) y el parámetro `gcs` de las peticiones de Google.
6. **«Rechazar» y el mismo peso visual**: se buscan los botones por texto (ES/EN) o por los selectores de 8 gestores de consentimiento conocidos, y se comparan área, tamaño de letra y relleno.
7. **La versión corregida usa Consent Mode «básico»**: ninguna etiqueta de Google carga antes de elegir. El modo «avanzado» (pings sin cookies antes del consentimiento) es legal en algunos casos, pero el criterio de este proyecto es 0 terceros de marketing antes de elegir.
8. **Modelo de negocio corregido**: el escaneo es gratis y es el gancho; se cobra la corrección (US$600–1.500). Nadie quiere otra suscripción solo para saber que su banner falla.
9. **Informe en PDF con Playwright** (mismo navegador que el escaneo), autónomo, en español e inglés; la evidencia está en lenguaje llano.
10. **Escaneo recurrente**: cada escaneo se guarda con fecha y se compara con el anterior (proveedores nuevos o desaparecidos por escenario, hallazgos nuevos o resueltos). En la demo, la comparación «rota → corregida» resuelve los 7 hallazgos.
11. **Página estática generada con Python**, como en PP05, PP06 y PP18. No hay un escáner público en la web: escanear sitios de terceros sin permiso no es aceptable.
