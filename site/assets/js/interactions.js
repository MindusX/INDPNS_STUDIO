(function () {
  "use strict";
  document.querySelectorAll("[data-acc]").forEach(function (button) {
    var panel = document.getElementById(button.getAttribute("aria-controls"));
    function set(open) {
      button.setAttribute("aria-expanded", String(open));
      panel.hidden = !open;
      var step = button.closest(".step");
      if (step) step.classList.toggle("open", open);
    }
    set(button.hasAttribute("data-open"));
    button.addEventListener("click", function () { set(panel.hidden); });
  });
  document.querySelectorAll("[data-tabs]").forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll("[role=tab]"));
    function pick(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", String(on)); t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { pick(t); });
      t.addEventListener("keydown", function (e) {
        var step = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!step) return;
        e.preventDefault();
        var next = tabs[(i + step + tabs.length) % tabs.length]; pick(next); next.focus();
      });
    });
    pick(tabs[0]);
  });
  var dialog;
  document.querySelectorAll("[data-zoom]").forEach(function (button) {
    button.addEventListener("click", function () {
      if (!dialog) {
        dialog = document.createElement("dialog"); dialog.className = "viewer";
        dialog.addEventListener("click", function (e) { if (e.target === dialog || e.target.closest("button")) dialog.close(); });
        document.body.appendChild(dialog);
      }
      dialog.textContent = "";
      var close = document.createElement("button"); close.type = "button"; close.className = "btn btn-primary";
      close.textContent = window.studioT("ui.close"); dialog.appendChild(close);
      button.parentElement.querySelectorAll("img").forEach(function (img) {
        var copy = new Image(); copy.src = img.src; copy.alt = img.alt;
        if (img.closest(".phone")) copy.className = "tall";
        dialog.appendChild(copy);
      });
      if (dialog.showModal) { dialog.showModal(); dialog.scrollTop = 0; }
    });
  });
  var still = window.matchMedia("(prefers-reduced-motion:reduce)").matches;
  if (still || !("IntersectionObserver" in window)) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -5% 0px" });
  document.querySelectorAll(".sec .head, .mods, .gallery").forEach(function (el) {
    if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("reveal"); io.observe(el); }
  });
})();
