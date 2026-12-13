/* STUDIO INDPNS : bandeau + en-tête uniques, partagés par toutes les pages.
   Pour modifier le menu ou le bandeau : éditer UNIQUEMENT ce fichier.
   Chargé avant translations.js (les attributs data-i18n restent traduits) et navigation.js (menu mobile). */
(function () {
  "use strict";
  var html = `<div class="topbar"><div class="wrap"><p><strong data-i18n="k71b1da163">Our own product ecosystem</strong> <span data-i18n="kc7b94f3eb">Forge, Market, Cloud and Pay</span> <a href="/portfolio" data-i18n="k1762ad715">Explore our work</a><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></p></div></div><header class="header"><div class="wrap bar">
<a class="logo" href="/"><img src="/assets/icons/logo-mark.svg" alt="" width="40" height="40"><div><b>Studio</b> <span>INDPNS</span></div></a>
<button type="button" class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menu" data-i18n-aria-label="kd62ec99ab"><i></i><i></i><i></i></button>
<nav class="nav" id="nav" aria-label="Main navigation" data-i18n-aria-label="k847874d0f"><ul><li class="has-sub"><a data-i18n="k7fe4b4874" class="nl" href="/services">Services</a><button type="button" class="sub-toggle" aria-expanded="false" aria-controls="sub" aria-label="Show services list" data-i18n-aria-label="k689d3f389">▾</button><ul class="dropdown" id="sub"><li><a data-i18n="k24e1602fd" href="/services#websites">Custom Website Development</a></li><li><a data-i18n="ka03e86353" href="/services#web-apps">Web Application Development</a></li><li><a data-i18n="k6f7ffca8e" href="/services#saas">SaaS Platform Development</a></li><li><a data-i18n="k7d451e0f9" href="/services#ai">AI Integration and Automation</a></li><li><a data-i18n="k7790b2ff1" href="/services#ecommerce">E-commerce Development</a></li><li><a data-i18n="kf5069f871" href="/services#marketplaces">Marketplace Development</a></li><li><a data-i18n="kecdd5ba38" href="/services#payments">Fintech and Payment Integration</a></li><li><a data-i18n="kbe439fd89" href="/services#cloud">Cloud Infrastructure and Software Architecture</a></li><li><a data-i18n="ka35d0a3db" href="/services#modernization">Existing Platform Modernization</a></li><li><a data-i18n="kf24e743c1" href="/services#api">API Development and Integration</a></li><li><a data-i18n="k47e720e1c" href="/services#support">Software Maintenance and Technical Support</a></li></ul></li><li><a data-i18n="k97f7cde4f" class="nl" href="/solutions">Solutions</a></li><li><a data-i18n="k7d10cd4ca" class="nl" href="/portfolio">Portfolio</a></li><li><a data-i18n="k98f57346e" class="nl" href="/process">Process</a></li><li><a data-i18n="k33bd8ced1" class="nl" href="/pricing">Pricing</a></li><li><a data-i18n="k688ffd88a" class="nl" href="/about">About</a></li><li><a data-i18n="k583cd662a" class="nl" href="/resources">Resources</a></li><li><a data-i18n="k622ffe797" class="nl" href="/contact">Contact</a></li></ul>
<button type="button" class="theme-toggle" aria-label="Switch between light and dark mode" data-i18n-aria-label="k320db1847"><svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button><div class="lang" role="group" aria-label="Language / Langue / Idioma"><button type="button" data-lang="en" aria-pressed="true" aria-label="English" lang="en">EN</button><button type="button" data-lang="fr" aria-pressed="false" aria-label="Français" lang="fr">FR</button><button type="button" data-lang="es" aria-pressed="false" aria-label="Español" lang="es">ES</button></div>
<a data-i18n="k67121060f" class="btn btn-primary" href="/contact">Start a project</a></nav>
</div></header>`;
  var slot = document.getElementById("site-header");
  if (!slot) return;
  slot.outerHTML = html;
  var path = location.pathname.replace(/\/index\.html$/, "/").replace(/\.html$/, "");
  if (path.length > 1) path = path.replace(/\/$/, "");
  var section = "/" + (path.split("/")[1] || "");
  document.querySelectorAll(".nav a.nl").forEach(function (a) {
    var href = a.getAttribute("href");
    if (href === path || (href === section && section !== "/")) a.setAttribute("aria-current", "page");
  });
  var btn = document.querySelector(".theme-toggle");
  if (btn) btn.addEventListener("click", function () {
    var dark = document.documentElement.getAttribute("data-theme") !== "dark";
    document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
    try { localStorage.setItem("studio-theme", dark ? "dark" : "light"); } catch (e) { /* storage unavailable */ }
  });
})();
