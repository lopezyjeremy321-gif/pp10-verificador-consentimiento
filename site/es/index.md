---
title: "Verificador de consentimiento para tiendas | Jeiperd"
description: "Escaneo gratis: si Google, Meta y TikTok se disparan antes del consentimiento y si se respetan rechazo y GPC. Arreglo desde US$600. Pide tu escaneo."
url: "https://pp10-verificador-consentimiento.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

## Medido en una tienda demo, rota y corregida

«Moda Guayacán (demo)» es una tienda de moda inventada con dos versiones: una hecha como muchas tiendas (píxeles en el HTML, solo «Aceptar», Consent Mode concedido por defecto) y otra corregida. El escáner usó los scripts reales de Google, Meta y TikTok con identificadores falsos. Cifras de verificacion/resultados.json.

**3 → 0**trackers de marketing antes de elegir: rota → corregida

**7 → 0**hallazgos: rota → corregida

**2 → 0**píxeles de publicidad con la señal GPC: rota → corregida

**6 / 6**criterios de aceptación cumplidos

Qué cargó en cada escenario
| Escenario | Tienda rota | Tienda corregida |
| Sin tocar el banner | **antes:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel | **antes:** nada |
| El visitante pulsa «Rechazar» | **antes:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**tras el clic:** TikTok Pixel | **antes:** nada
**tras el clic:** nada |
| El visitante pulsa «Aceptar» | **antes:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**tras el clic:** TikTok Pixel | **antes:** nada
**tras el clic:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel |
| Con GPC, sin tocar el banner | **antes:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel | **antes:** nada |
| Con GPC, el visitante acepta | **antes:** Google Analytics 4 / Tag Manager, Meta Pixel (Facebook/Instagram), TikTok Pixel
**tras el clic:** TikTok Pixel | **antes:** nada
**tras el clic:** Google Analytics 4 / Tag Manager |

## Lo que ve el visitante

Rota: «Aceptar» en grande y el «rechazar» escondido tras un «configurar» diminuto.

Corregida: «Aceptar todo» y «Rechazar todo» del mismo tamaño, «Elegir» para el detalle y aviso de GPC si el navegador lo envía.

## Lo que encontró el informe en la tienda rota

- Alta

### Trackers de marketing antes de cualquier elección

**Arreglo:** Cargar Google, Meta y TikTok solo desde el gestor de consentimiento (GTM con activadores de consentimiento o bloqueo del CMP), nunca en el HTML de la página.

- Alta

### No hay «Rechazar» en la primera capa del banner

**Arreglo:** Poner «Rechazar todo» junto a «Aceptar todo» en la primera pantalla del banner (lo exigen la AEPD y el CEPD).

- Alta

### Consent Mode concede por defecto

**Arreglo:** Por defecto, las cuatro señales en denied; solo el clic del visitante las cambia a granted.

- Alta

### Después de «rechazar» siguen los trackers

**Arreglo:** Que «rechazar» deje el Consent Mode en denied y que las etiquetas de Meta/TikTok tengan la condición de consentimiento de marketing.

- Alta

### Se ignora la señal GPC del navegador

**Arreglo:** Leer navigator.globalPrivacyControl y, si es true, dejar la publicidad denegada y no cargar Meta ni TikTok (California y otros estados lo exigen).

- Media

### Consent Mode incompleto: faltan las señales v2

**Arreglo:** Añadir ad_user_data y ad_personalization (obligatorias para usar audiencias de Google en el EEE desde marzo de 2024).

- Baja

### Falta el enlace «No vender ni compartir mis datos»

**Arreglo:** Añadir en el pie un enlace «No vender ni compartir mis datos personales» que desactive la publicidad.

### Informes de ejemplo

- [Informe completo, tienda rota (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/mala/informe_es.pdf)
- [Informe completo, tienda corregida (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/corregida/informe_es.pdf)
- [Escaneo gratis de 2 páginas (PDF)](https://pp10-verificador-consentimiento.vercel.app/informes/prospeccion/prospeccion_es.pdf)
- [Tienda rota](https://pp10-verificador-consentimiento.vercel.app/tienda/mala/)
- [Tienda corregida](https://pp10-verificador-consentimiento.vercel.app/tienda/corregida/)
- [Video de 70 segundos (sin sonido, con texto)](https://pp10-verificador-consentimiento.vercel.app/media/demo.mp4)

## Cómo funciona

- Un navegador sin pantalla abre tu página como lo haría un visitante, cinco veces: sin tocar el banner, rechazando, aceptando, y dos veces con la señal Global Privacy Control activada.
- Cada petición a terceros y cada cookie se compara con una base de firmas de 20 proveedores de publicidad y analítica; reconoce 8 gestores de consentimiento.
- Lee Consent Mode en la página (default y update, las cuatro señales v2) y en el parámetro gcs de las peticiones de Google.
- Comprueba que «Rechazar» está en la primera capa con el mismo peso que «Aceptar», y que existe el enlace «No vender ni compartir» que piden algunos estados de EE. UU.
- Recibes un informe en español e inglés con evidencia y el arreglo exacto. El escaneo mensual compara con el anterior y avisa de trackers nuevos.

### Para quién es

La responsable de e-commerce de una tienda de moda en Madrid que instaló un banner de cookies hace dos años y nunca ha comprobado si Meta sigue disparándose antes del clic.

## Precio

El escaneo es gratis. La corrección (Google Tag Manager, Consent Mode v2, tu gestor de consentimiento, etiquetas de Meta y TikTok con condición de consentimiento y nueva prueba en los cinco escenarios): US$600–1.500 según el número de etiquetas y sitios.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Lo que esto no es

- No es asesoría legal ni servicio de DPO. Muestra lo que ve un navegador; lo que la ley exige en tu caso lo dicen tu abogado o tu DPO.
- Pasivo: solo visita páginas públicas como un visitante y pulsa los botones del banner. Los sitios de clientes se escanean con permiso escrito.
- La tienda, los productos y los identificadores son inventados. En esta copia publicada el navegador bloquea todos los scripts de terceros (Content Security Policy), así que aquí nadie es rastreado; el escáner se ejecuta en local.

### Lo que todavía no está resuelto

- Los banners dentro de iframes o shadow DOM de gestores desconocidos pueden necesitar un selector propio del sitio.
- Revisa la portada en cada pasada; el pago y la cuenta necesitan sus propias URL.
- El etiquetado del lado del servidor (sGTM) no se ve desde el navegador: esos casos necesitan acceso al servidor de etiquetas.

[Código en GitHub](https://github.com/lopezyjeremy321-gif/pp10-verificador-consentimiento)

## Preguntas frecuentes

### ¿Cuánto cuesta corregir un banner de cookies que carga los píxeles de Meta y TikTok antes del consentimiento?

El escaneo es gratis; la corrección cuesta US$600–1.500 según el número de etiquetas y sitios. Incluye Google Tag Manager, Consent Mode v2, tu gestor de consentimiento, etiquetas de Meta y TikTok con condición de consentimiento y una nueva prueba en los cinco escenarios.

### ¿Qué revisa exactamente el escaneo gratis de consentimiento de cookies en mi tienda?

Visita tu página como un visitante en cinco escenarios (banner sin tocar, rechazar, aceptar y dos veces con Global Privacy Control) y muestra qué trackers se disparan antes de cualquier clic. También lee Consent Mode v2 y comprueba que «Rechazar» esté en la primera capa junto a «Aceptar».

### ¿El escaneo detecta si mi tienda ignora la señal Global Privacy Control?

Sí, dos de los cinco escenarios se hacen con GPC activado. En la versión rota de la tienda demo, 2 píxeles publicitarios seguían cargando con GPC; tras la corrección, 0.

### ¿Un escaneo desde el navegador ve el etiquetado del lado del servidor o las páginas de pago?

El etiquetado del lado del servidor (sGTM) no se ve desde el navegador; esos casos necesitan acceso al servidor de etiquetas. Cada pasada revisa la página de inicio, así que el checkout y la cuenta necesitan sus propias URL.

### ¿El informe de consentimiento de cookies es asesoría legal sobre RGPD o CPRA?

No. No es asesoría legal ni servicio de DPO: muestra lo que ve un navegador, y lo que la ley exige en tu caso lo dicen tu abogado o tu DPO.

### ¿Necesitas acceso a mi sitio para hacer el escaneo?

No, el escaneo es pasivo: solo visita páginas públicas como un visitante y pulsa los botones del banner. Los sitios de clientes se escanean con permiso por escrito.

### ¿Qué es Google Consent Mode v2 y qué cambió respecto a la versión 1?

Es la forma en que las etiquetas de Google ajustan su comportamiento a la elección de consentimiento del visitante. La versión 2 añade dos señales, ad_user_data y ad_personalization, a las ya existentes ad_storage y analytics_storage.

### ¿Por qué importan ad_user_data y ad_personalization para mis audiencias de Google Ads?

La página indica que son obligatorias para usar audiencias de Google en el EEE desde marzo de 2024. A la tienda demo rota le faltaban las dos, uno de sus siete hallazgos.

### ¿Qué diferencia hay entre Consent Mode básico y avanzado?

En el modo básico ninguna etiqueta de Google carga hasta que el visitante elige; en el avanzado cargan y envían pings sin cookies antes del consentimiento. La demo corregida usa el básico, con el criterio de cero terceros de marketing antes de elegir.

### ¿Consent Mode avanzado es ilegal en Europa?

No necesariamente; puede ser aceptable en algunos casos, pero eso depende de tu situación y de tu abogado. Este proyecto usa sin más el criterio más estricto: nada de marketing antes de elegir.

### ¿Cómo deberían quedar los valores por defecto de Consent Mode en una tienda que vende en la UE?

En la tienda demo corregida, las cuatro señales empiezan en denied y solo el clic del visitante las cambia a granted. La tienda rota las tenía concedidas por defecto.

### ¿Cómo lee el escáner mi configuración de Consent Mode?

En dos sitios: el dataLayer de la página, con los comandos default y update de las cuatro señales v2, y el parámetro gcs que llevan las peticiones de Google.

### ¿Qué es la señal Global Privacy Control?

Un ajuste del navegador que indica a los sitios que el visitante no quiere que se vendan ni se compartan sus datos. Llega al sitio como la cabecera Sec-GPC: 1 y como navigator.globalPrivacyControl igual a true.

### ¿Tengo que respetar Global Privacy Control si vendo a clientes de California?

La página indica que California y otros estados lo exigen. Si te aplica a tu negocio hay que confirmarlo con tu abogado; el escaneo solo muestra si tu sitio lo respeta.

### ¿Cómo debería reaccionar mi tienda cuando el navegador del visitante envía GPC?

Leer navigator.globalPrivacyControl y, si es true, dejar la publicidad denegada y no cargar Meta ni TikTok. La demo corregida además muestra al visitante un aviso de que detectó GPC.

### ¿Cómo simula el escáner a un visitante con GPC activado?

Igual que lo envía un navegador: pone navigator.globalPrivacyControl en true y añade la cabecera Sec-GPC: 1, una vez sin tocar el banner y otra aceptando.

### ¿Por qué el botón «Rechazar» debe estar en la primera capa del banner de cookies?

Porque, como recoge la página, la AEPD y el CEPD esperan que rechazar sea tan fácil como aceptar. El arreglo es poner «Rechazar todo» junto a «Aceptar todo» en la primera pantalla.

### ¿Cómo decide el escáner si «Rechazar» tiene el mismo peso que «Aceptar»?

Encuentra los botones por su texto en español o inglés, o por los selectores de 8 gestores de consentimiento conocidos, y compara su área, tamaño de letra y relleno.

### ¿Seguir navegando es una forma válida de aceptar cookies?

Las guías europeas en general no consideran que hacer scroll o seguir navegando sea un consentimiento válido; el banner de la tienda rota usaba esa fórmula a propósito. Esto no es asesoría legal.

### ¿Por qué los píxeles de Meta y TikTok se disparan antes de que el visitante acepte las cookies?

Normalmente porque están pegados directamente en el HTML de la página en lugar de cargarlos el gestor de consentimiento. Así estaba hecha la tienda demo rota, que disparaba 3 trackers antes de cualquier elección.

### ¿Cómo evito que las etiquetas de marketing carguen antes del consentimiento?

Carga Google, Meta y TikTok solo desde el gestor de consentimiento, con activadores de consentimiento en Google Tag Manager o bloqueo del CMP, nunca directamente en el HTML de la página.

### Mi banner tiene botón «Rechazar» pero los píxeles siguen disparándose. ¿Por qué?

Rechazar tiene que dejar Consent Mode en denied, y las etiquetas de Meta y TikTok necesitan una condición de consentimiento de marketing. En la tienda demo rota, TikTok seguía disparándose después de pulsar «Rechazar».

### ¿Qué es una plataforma de gestión del consentimiento (CMP)?

Un CMP es la herramienta detrás del banner de cookies que guarda la elección del visitante y se la pasa a las etiquetas. El escáner reconoce 8 gestores de consentimiento.

### ¿Qué trackers reconoce el escáner de consentimiento?

Compara cada petición a terceros y cada cookie con una base de firmas de 20 proveedores de publicidad y analítica, entre ellos Google Analytics 4 y Tag Manager, Meta Pixel y TikTok Pixel.

### ¿Qué hallazgos encontró el informe en la tienda demo rota?

Siete, cinco de gravedad alta: trackers antes de elegir, sin «Rechazar» en la primera capa, Consent Mode concedido por defecto, trackers tras rechazar y GPC ignorado; más señales v2 faltantes y sin enlace «No vender».

### ¿Cómo es el informe de consentimiento de cookies que recibo?

Un PDF en español e inglés con la evidencia de cada hallazgo en lenguaje llano, su gravedad y el arreglo exacto. La página enlaza informes de ejemplo de la tienda rota y de la corregida.

### ¿Qué diferencia hay entre el escaneo gratis y el informe completo?

El escaneo gratis es un PDF de dos páginas para ver si algo falla; el informe completo cubre los cinco escenarios con evidencia y arreglos. Hay ejemplos de los dos enlazados en la página.

### ¿Qué incluye la corrección del banner de cookies además del escaneo?

Google Tag Manager, Consent Mode v2, tu gestor de consentimiento, etiquetas de Meta y TikTok con condición de consentimiento y una nueva prueba en los mismos cinco escenarios.

### ¿Qué hace que la corrección de cookies cueste cerca de US$600 o cerca de US$1.500?

El número de etiquetas y de sitios. Una sola tienda con pocas etiquetas queda en la parte baja; más etiquetas o más sitios suben el precio.

### ¿Cómo sé que la corrección funcionó de verdad?

Se vuelven a pasar los mismos cinco escenarios después del arreglo. En la demo, los trackers antes de elegir pasaron de 3 a 0, los hallazgos de 7 a 0 y los píxeles de publicidad con GPC de 2 a 0.

### ¿Qué pasa después de la corrección si alguien añade un píxel nuevo más adelante?

Cada escaneo se guarda con su fecha y se compara con el anterior: lista los proveedores que aparecieron o desaparecieron en cada escenario y los hallazgos nuevos o resueltos.

### ¿Cuánto tarda un escaneo de consentimiento?

En la tienda demo, los cinco escenarios tardaron 53,7 segundos en la versión rota y 41,6 en la corregida.

### ¿Qué criterios de aceptación cumplió la tienda demo corregida?

Seis de seis: los 3 píxeles detectados antes del consentimiento, GPC ignorado detectado, 0 terceros de marketing antes de elegir en la corregida, rechazo y GPC respetados y todo cargando al aceptar.

### ¿La demo usó los scripts reales de Google, Meta y TikTok?

Sí, los scripts reales con identificadores falsos, cargados desde 127.0.0.1, así que las firmas se probaron contra el comportamiento real de cada proveedor sin que llegara ningún dato a una cuenta real.

### ¿Me rastrean si abro la tienda demo rota en línea?

No. En la copia publicada, una Content Security Policy bloquea todo script de terceros, así que nadie es rastreado; el escáner se ejecuta en local.

### ¿El escáner de consentimiento de cookies es de código abierto?

Sí, el código está en GitHub con licencia MIT y tiene 9 pruebas.

### ¿Cómo ejecuto el escáner de consentimiento desde la línea de comandos?

Ejecuta python -m consent_check escanear seguido de la URL y un nombre de cliente, o usa prospectar con un archivo de lista para revisar varios sitios; solo escanea sitios con permiso por escrito.

### ¿Por qué no hay una versión en línea del escáner donde pegar cualquier URL?

Porque escanear sitios de terceros sin permiso no es aceptable. Los sitios de clientes se escanean con permiso por escrito.

### ¿El escáner ve un banner de cookies dentro de un iframe o un shadow DOM?

No siempre: los banners dentro de iframes o shadow DOM de gestores desconocidos pueden necesitar un selector escrito para ese sitio.

### ¿Qué es el etiquetado del lado del servidor y por qué oculta trackers a un escaneo?

Con Google Tag Manager del lado del servidor, el navegador envía los datos a tu propio servidor de etiquetas, que los reenvía a los proveedores. Un escaneo desde el navegador solo ve el primer salto, así que hace falta acceso a ese servidor.

### ¿A qué leyes de privacidad apunta el escaneo de consentimiento?

Está pensado para tiendas online de la UE y de estados de EE. UU. con ley de privacidad, con el RGPD, la LSSI y la CPRA en mente. Muestra lo que ve un navegador y no es asesoría legal.

### ¿Qué es la LSSI y qué tiene que ver con las cookies?

La LSSI es la ley española de servicios de la sociedad de la información e incluye la norma sobre cookies y tecnologías similares que aplica la AEPD. Tu abogado puede decirte cómo se aplica a tu tienda.

### ¿Qué es el enlace «No vender ni compartir mis datos personales»?

Es un enlace en el pie que piden algunos estados de EE. UU. y que debe desactivar la publicidad para ese visitante. El escaneo comprueba que exista; a la tienda demo rota le faltaba.

### ¿Cómo es un banner de cookies que respeta al visitante?

En la demo corregida, «Aceptar todo» y «Rechazar todo» tienen el mismo tamaño en la primera pantalla, «Elegir» abre el detalle y aparece un aviso si el navegador envía GPC.

### ¿Qué hacía mal a la vista el banner roto?

«Aceptar» era grande y «rechazar» quedaba escondido tras un «configurar» diminuto, que es el patrón que el escáner marca al comparar los dos botones.

### ¿Para quién está pensado el escaneo de consentimiento de cookies?

Para alguien como la responsable de e-commerce de una tienda de moda en Madrid que instaló un banner de cookies hace dos años y nunca comprobó si Meta sigue disparándose antes del clic.

### ¿Moda Guayacán es una tienda real?

No. Es una tienda de moda inventada con dos versiones, rota y corregida, y sus identificadores de Google, Meta y TikTok son falsos.

### ¿Cómo pido el escaneo gratis de mi tienda?

Usa el botón de la página para pedir el escaneo gratis o agenda 15 minutos; también puedes escribir por correo o WhatsApp. Se trabaja desde República Dominicana (UTC-4).

### ¿Por qué el escaneo es gratis y la corrección se paga, en lugar de una suscripción mensual?

Porque el escaneo sirve para mostrar si el banner falla, y el trabajo que vale la pena pagar es arreglarlo. Nadie quiere otra suscripción solo para saber que su banner falla.

### ¿La página del caso es accesible?

Sí. axe encontró 0 violaciones de WCAG 2.2 AA en las páginas en inglés y en español y en la tienda corregida, en modo claro y oscuro.
