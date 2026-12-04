(function () {
  "use strict";
  var burger = document.querySelector(".burger"), nav = document.getElementById("nav");
  if (!burger || !nav) return;
  var wide = window.matchMedia("(min-width:1180px)");
  var outside = [document.querySelector("main"), document.querySelector(".footer")];
  function set(open) {
    burger.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("open", open);
    document.body.classList.toggle("menu-open", open);
    outside.forEach(function (el) { if (el) el.inert = open; });
  }
  burger.addEventListener("click", function () { set(burger.getAttribute("aria-expanded") !== "true"); });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
  wide.addEventListener("change", function () { set(false); });
  var sub = nav.querySelector(".has-sub"), toggle = sub && sub.querySelector(".sub-toggle");
  function setSub(open) { sub.classList.toggle("open", open); toggle.setAttribute("aria-expanded", String(open)); }
  if (sub) {
    toggle.addEventListener("click", function (e) { setSub(e.detail && wide.matches ? true : !sub.classList.contains("open")); });
    sub.addEventListener("mouseenter", function () { if (wide.matches) setSub(true); });
    sub.addEventListener("mouseleave", function () { if (wide.matches) setSub(false); });
    sub.addEventListener("focusout", function (e) { if (!sub.contains(e.relatedTarget)) setSub(false); });
    document.addEventListener("click", function (e) { if (!sub.contains(e.target)) setSub(false); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (sub) setSub(false);
    if (burger.getAttribute("aria-expanded") === "true") { set(false); burger.focus(); }
  });
})();
