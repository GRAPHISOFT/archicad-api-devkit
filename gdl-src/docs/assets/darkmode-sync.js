// Shares the dark-mode choice with the Doxygen API docs (doxygen-awesome stores it in localStorage on the same origin).
(function () {
  var LIGHT_IN_DARK = "prefers-light-mode-in-dark-mode";
  var DARK_IN_LIGHT = "prefers-dark-mode-in-light-mode";
  var systemDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;

  function doxygenWantsDark() {
    return systemDark ? !localStorage.getItem(LIGHT_IN_DARK) : !!localStorage.getItem(DARK_IN_LIGHT);
  }

  function storeForDoxygen(dark) {
    localStorage.removeItem(LIGHT_IN_DARK);
    localStorage.removeItem(DARK_IN_LIGHT);
    if (systemDark && !dark) localStorage.setItem(LIGHT_IN_DARK, true);
    if (!systemDark && dark) localStorage.setItem(DARK_IN_LIGHT, true);
  }

  try {
    var scheme = doxygenWantsDark() ? "slate" : "default";
    var inputs = document.querySelectorAll('[data-md-component="palette"] input');
    inputs.forEach(function (input) {
      input.addEventListener("change", function () {
        setTimeout(function () {
          storeForDoxygen(document.body.getAttribute("data-md-color-scheme") === "slate");
        }, 0);
      });
    });
    if (document.body.getAttribute("data-md-color-scheme") !== scheme) {
      var target = Array.prototype.find.call(inputs, function (i) { return i.getAttribute("data-md-color-scheme") === scheme; });
      if (target) {
        target.checked = true;
        target.dispatchEvent(new Event("change", { bubbles: true }));
      } else {
        document.body.setAttribute("data-md-color-scheme", scheme);
      }
    }
  } catch (e) { /* storage unavailable: keep the default scheme */ }
})();
