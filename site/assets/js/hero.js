/* Animation d'ouverture de l'accueil : Studio INDPNS au centre, ses métiers en orbite.
   Respecte prefers-reduced-motion (image fixe) et se met en pause hors écran. */
(function () {
  "use strict";
  var box = document.querySelector(".orbit");
  if (!box) return;
  var NS = "http://www.w3.org/2000/svg";
  var ICON = {
    web: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
    apps: '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M8 14h8"/>',
    saas: '<path d="M12 3 3 8l9 5 9-5-9-5z"/><path d="m3 13 9 5 9-5M3 17.5l9 5 9-5" opacity=".6"/>',
    ai: '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 16v4M17 18h4M5 4v3M3.5 5.5h3"/>',
    cloud: '<path d="M7 18a4.5 4.5 0 0 1-.6-8.96A6 6 0 0 1 18 9.5a4.2 4.2 0 0 1-.5 8.5z"/>',
    pay: '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
    api: '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>',
    data: '<ellipse cx="12" cy="6" rx="7.5" ry="3"/><path d="M4.5 6v6c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V6M4.5 12v6c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3v-6"/>'
  };
  var NODES = [
    { id: "ai", label: "AI", i18n: "kaadc62c2c", ring: 0, a: 0.4, s: 0.2 },
    { id: "pay", label: "Pay", ring: 0, a: 3.6, s: 0.2 },
    { id: "web", label: "Web", ring: 1, a: 1.2, s: -0.13 },
    { id: "saas", label: "SaaS", ring: 1, a: 3.4, s: -0.13 },
    { id: "cloud", label: "Cloud", ring: 1, a: 5.2, s: -0.13 },
    { id: "apps", label: "Apps", ring: 2, a: 0.1, s: 0.085 },
    { id: "api", label: "API", ring: 2, a: 2.5, s: 0.085 },
    { id: "data", label: "Data", ring: 2, a: 4.4, s: 0.085 }
  ];
  var RX = [245, 375, 490], RY = 0.5, TILT = -9 * Math.PI / 180, CX = 500, CY = 380, VW = 1000, VH = 760;
  function pos(ring, ang) {
    var x = RX[ring] * Math.cos(ang), y = RX[ring] * RY * Math.sin(ang);
    return { x: CX + x * Math.cos(TILT) - y * Math.sin(TILT), y: CY + x * Math.sin(TILT) + y * Math.cos(TILT), d: (Math.sin(ang) + 1) / 2 };
  }
  var nodes = NODES.map(function (n, idx) {
    var el = document.createElement("div"); el.className = "node";
    var badge = document.createElement("span"); badge.className = "badge"; badge.style.setProperty("--i", idx);
    badge.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICON[n.id] + "</svg>";
    var lab = document.createElement("span"); lab.className = "lab";
    if (n.i18n && window.studioT) lab.setAttribute("data-i18n", n.i18n);
    lab.textContent = n.i18n && window.studioT ? window.studioT(n.i18n) : n.label;
    badge.appendChild(lab); el.appendChild(badge); box.appendChild(el);
    return { n: n, el: el };
  });
  var dustG = box.querySelector(".dust"), dust = [], k;
  for (k = 0; k < 44; k++) {
    var c = document.createElementNS(NS, "circle"), ring = k % 3;
    var d = { c: c, ring: ring, a: Math.random() * 6.283, s: (0.02 + Math.random() * 0.07) * (k % 2 ? 1 : -1), r: 1.2 + Math.random() * 2.2, off: 0.9 + Math.random() * 0.22 };
    c.setAttribute("r", d.r.toFixed(1)); c.setAttribute("class", "dot"); c.style.animationDelay = (1 + Math.random() * 1.6).toFixed(2) + "s";
    dustG.appendChild(c); dust.push(d);
  }
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var t0 = performance.now(), raf = 0, visible = true;
  function draw(t) {
    nodes.forEach(function (o) {
      var p = pos(o.n.ring, o.n.a + o.n.s * t), sc = 0.8 + 0.32 * p.d;
      o.el.style.left = (p.x / VW * 100).toFixed(2) + "%"; o.el.style.top = (p.y / VH * 100).toFixed(2) + "%";
      o.el.style.opacity = (0.55 + 0.45 * p.d).toFixed(2); o.el.style.zIndex = String(Math.round(p.d * 10));
      o.el.style.transform = "translate(-50%,-50%) scale(" + sc.toFixed(3) + ")";
    });
    dust.forEach(function (d) {
      var ang = d.a + d.s * t, x = RX[d.ring] * d.off * Math.cos(ang), y = RX[d.ring] * d.off * RY * Math.sin(ang);
      d.c.setAttribute("cx", (CX + x * Math.cos(TILT) - y * Math.sin(TILT)).toFixed(1));
      d.c.setAttribute("cy", (CY + x * Math.sin(TILT) + y * Math.cos(TILT)).toFixed(1));
    });
  }
  function loop(now) { draw((now - t0) / 1000); if (visible && !document.hidden) raf = requestAnimationFrame(loop); else raf = 0; }
  function start() { if (!raf && !reduce) raf = requestAnimationFrame(loop); }
  draw(0);
  if (!reduce) {
    start();
    if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) start(); }).observe(box);
    document.addEventListener("visibilitychange", function () { if (!document.hidden) start(); });
  }
  document.addEventListener("studio:lang", function () {
    box.querySelectorAll(".lab[data-i18n]").forEach(function (l) { l.textContent = window.studioT(l.getAttribute("data-i18n")); });
  });
})();
