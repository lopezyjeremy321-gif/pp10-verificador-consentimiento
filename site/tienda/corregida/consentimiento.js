/* VERSIÓN CORREGIDA (demo): Consent Mode v2 "básico" + carga condicionada + GPC.
   - Por defecto TODO denegado (las cuatro señales v2) y ningún script de terceros se carga.
   - "Aceptar" y "Rechazar" en la primera capa, con el mismo tamaño y estilo.
   - Analítica (GA4) solo si se acepta analítica; Meta y TikTok solo si se acepta publicidad.
   - Si el navegador envía GPC, la publicidad queda denegada siempre (California/CPRA: "no vender ni compartir").
   - Enlace permanente "No vender ni compartir mis datos personales" y "Preferencias de cookies" en el pie.
   Identificadores falsos: no envían datos a ninguna cuenta real. */
(function () {
  "use strict";
  var CLAVE = "consentimiento-v2";
  var GPC = navigator.globalPrivacyControl === true;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied", wait_for_update: 500 });

  var cargados = {};
  function cargar(id, src) {
    if (cargados[id]) return; cargados[id] = true;
    var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s);
  }
  function google() { gtag("js", new Date()); gtag("config", "G-DEMO000000"); cargar("ga", "https://www.googletagmanager.com/gtag/js?id=G-DEMO000000"); }
  function meta() {
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
    fbq("init", "000000000000000"); fbq("track", "PageView");
  }
  function tiktok() {
    if (window.ttq) return;
    var ttq = window.ttq = []; window.TiktokAnalyticsObject = "ttq";
    ["page", "track"].forEach(function (m) { ttq[m] = function () { ttq.push([m].concat([].slice.call(arguments))); }; });
    cargar("tt", "https://analytics.tiktok.com/i18n/pixel/events.js?sdkid=CDEMO0000000000000000&lib=ttq");
    ttq.page();
  }

  function leer() { try { return JSON.parse(localStorage.getItem(CLAVE) || "null"); } catch (e) { return null; } }
  function guardar(c) { try { localStorage.setItem(CLAVE, JSON.stringify(c)); } catch (e) {} }
  function aplicar(c) {
    var pub = !!c.publicidad && !GPC;
    gtag("consent", "update", { analytics_storage: c.analitica ? "granted" : "denied", ad_storage: pub ? "granted" : "denied",
                                ad_user_data: pub ? "granted" : "denied", ad_personalization: pub ? "granted" : "denied" });
    if (c.analitica || pub) google();
    if (pub) { meta(); tiktok(); }
    window.__consentimiento = { eleccion: c, gpc: GPC, publicidad_efectiva: pub };
  }

  function $(id) { return document.getElementById(id); }
  function cerrar() { $("banner").hidden = true; }
  function decidir(c) { c.fecha = new Date().toISOString(); guardar(c); aplicar(c); cerrar(); }

  document.addEventListener("DOMContentLoaded", function () {
    var b = $("banner");
    if (GPC) { $("b-gpc").hidden = false; $("c-pub").disabled = true; }
    $("b-aceptar").onclick = function () { decidir({ analitica: true, publicidad: true }); };
    $("b-rechazar").onclick = function () { decidir({ analitica: false, publicidad: false }); };
    $("b-config").onclick = function () { var p = $("b-panel"); p.hidden = !p.hidden; this.setAttribute("aria-expanded", String(!p.hidden)); };
    $("b-guardar").onclick = function () { decidir({ analitica: $("c-ana").checked, publicidad: $("c-pub").checked && !GPC }); };
    $("pie-preferencias").onclick = function () { b.hidden = false; $("b-titulo").focus(); };
    $("pie-no-vender").onclick = function () {
      var c = leer() || { analitica: false };
      c.publicidad = false; decidir(c);
      $("pie-estado").textContent = "Hecho: no vendemos ni compartimos tus datos para publicidad.";
    };
    var c = leer();
    if (c) { aplicar(c); cerrar(); } else { b.hidden = false; }
  });
})();
