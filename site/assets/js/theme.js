/* Mode clair par défaut ; le choix du visiteur est mémorisé. Chargé dans <head> pour éviter tout clignotement. */
(function () {
  try { if (localStorage.getItem("studio-theme") === "dark") document.documentElement.setAttribute("data-theme", "dark"); } catch (e) { /* storage unavailable */ }
})();
