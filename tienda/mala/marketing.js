/* VERSIÓN MAL HECHA A PROPÓSITO (demo). Es lo que se encuentra en muchas tiendas:
   - Google Analytics 4, Meta Pixel y TikTok Pixel se cargan al abrir la página, ANTES de cualquier elección.
   - Consent Mode "v2" mal configurado: todo concedido por defecto y faltan ad_user_data y ad_personalization.
   - La señal GPC (Global Privacy Control) del navegador se ignora.
   Identificadores falsos: no envían datos a ninguna cuenta real. */
(function () {
  function cargar(src) { var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s); }

  // Google: gtag.js + Consent Mode con valores por defecto concedidos e incompletos
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  gtag("consent", "default", { ad_storage: "granted", analytics_storage: "granted" });
  gtag("js", new Date());
  gtag("config", "G-DEMO000000");
  cargar("https://www.googletagmanager.com/gtag/js?id=G-DEMO000000");

  // Meta Pixel (fragmento oficial, sin consentimiento)
  !function (f, b, e, v, n, t, s) {
    if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
    if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = [];
    t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
  }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
  fbq("init", "000000000000000");
  fbq("track", "PageView");

  // TikTok Pixel (fragmento oficial, sin consentimiento)
  !function (w, d, t) {
    w.TiktokAnalyticsObject = t; var ttq = w[t] = w[t] || [];
    ttq.methods = ["page", "track", "identify", "instances", "debug", "on", "off", "once", "ready", "alias", "group", "enableCookie", "disableCookie", "holdConsent", "revokeConsent", "grantConsent"];
    ttq.setAndDefer = function (t, e) { t[e] = function () { t.push([e].concat(Array.prototype.slice.call(arguments, 0))); }; };
    for (var i = 0; i < ttq.methods.length; i++) ttq.setAndDefer(ttq, ttq.methods[i]);
    ttq.load = function (e, n) {
      var r = "https://analytics.tiktok.com/i18n/pixel/events.js";
      ttq._i = ttq._i || {}; ttq._i[e] = []; ttq._i[e]._u = r; ttq._t = ttq._t || {}; ttq._t[e] = +new Date(); ttq._o = ttq._o || {}; ttq._o[e] = n || {};
      var o = d.createElement("script"); o.type = "text/javascript"; o.async = !0; o.src = r + "?sdkid=" + e + "&lib=" + t;
      var a = d.getElementsByTagName("script")[0]; a.parentNode.insertBefore(o, a);
    };
    ttq.load("CDEMO0000000000000000");
    ttq.page();
  }(window, document, "ttq");

  // Banner decorativo: "Aceptar" grande, sin "Rechazar" en la primera capa; rechazar no apaga nada.
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.getElementById("banner");
    if (localStorage.getItem("cookies-mala")) { b.hidden = true; return; }
    document.getElementById("b-aceptar").onclick = function () { localStorage.setItem("cookies-mala", "si"); b.hidden = true; };
    document.getElementById("b-config").onclick = function () { document.getElementById("b-panel").hidden = false; };
    document.getElementById("b-rechazar").onclick = function () { localStorage.setItem("cookies-mala", "no"); b.hidden = true; };
  });
})();
