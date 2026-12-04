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
  var still = window.matchMedia("(prefers-reduced-motion:reduce)").matches;
  if (still || !("IntersectionObserver" in window)) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -5% 0px" });
  document.querySelectorAll(".sec .head, .project, .case .thumb").forEach(function (el) {
    if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add("reveal"); io.observe(el); }
  });
})();
