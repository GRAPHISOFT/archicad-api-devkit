// Integrates the GDL Center into the Doxygen API docs: adds the "GDL Center" node to the navigation tree
// and the GDL pages to the Doxygen search. Loaded after navtreedata.js (see README.md).
(function () {
  if (typeof NAVTREE !== "undefined" && !NAVTREE.some(function (n) { return n[0] === "GDL Center"; })) {
    NAVTREE.push(["GDL Center", "gdl/index.html", [
      ["GDL Docs", "gdl/docs/reference-guide/gdl-guide/index.html", null],
      ["Learning", "gdl/learning/basics/about-gdl/index.html", null],
      ["Tips & Tricks", "gdl/tips-and-tricks/tips-tricks/index.html", null]
    ]]);
  }

  var src = (document.currentScript && document.currentScript.src) || "";
  var base = /\/gdl\/assets\/gdl-nav\.js/.test(src)
    ? src.replace(/assets\/gdl-nav\.js.*$/, "")
    : src.replace(/[^\/]*$/, "") + "gdl/";
  var entries = null;

  var loader = document.createElement("script");
  loader.src = base + "assets/gdl-search-data.js";
  loader.onload = function () { entries = window.GDL_SEARCH || null; };
  document.head.appendChild(loader);

  function toSearchData(resultsPath) {
    var byTitle = {};
    var order = [];
    entries.forEach(function (e) {
      if (!byTitle[e[0]]) { byTitle[e[0]] = []; order.push(e[0]); }
      byTitle[e[0]].push([resultsPath + "../gdl/" + e[1], 1, e[2]]);
    });
    return order.map(function (title, i) { return ["gdl_" + i, [title].concat(byTitle[title])]; });
  }

  // The tree index does not know the GDL pages, so Doxygen falls back to selecting the API root on the landing page.
  function selectGdlCenterOnLandingPage() {
    var host = document.getElementById("nav-tree-contents");
    if (!host || !document.querySelector(".gdl-landing")) return;
    var expanded = false;
    var timer;
    function apply() {
      var items = Array.prototype.slice.call(host.querySelectorAll(".item"));
      var mine = items.filter(function (i) { return /GDL Center$/.test(i.textContent.trim()); })[0];
      if (!mine) return;
      if (!mine.classList.contains("selected")) {
        items.forEach(function (i) { i.classList.remove("selected"); i.removeAttribute("id"); });
        mine.classList.add("selected");
        mine.id = "selected";
      }
      // Expand only after Doxygen has finished (re)building the tree, otherwise the node collapses again.
      clearTimeout(timer);
      timer = setTimeout(function () {
        var children = mine.nextElementSibling;
        if (!expanded && (!children || children.style.display === "none")) { expanded = true; mine.querySelector("a").click(); }
      }, 400);
    }
    new MutationObserver(apply).observe(host, { childList: true, subtree: true, attributes: true, attributeFilter: ["class"] });
    apply();
  }

  document.addEventListener("DOMContentLoaded", selectGdlCenterOnLandingPage);

  // Doxygen builds its result list in createResults(); add the GDL entries after the first batch.
  document.addEventListener("DOMContentLoaded", function () {
    if (typeof createResults !== "function" || typeof searchBox === "undefined") return;
    var original = createResults;
    window.createResults = function (resultsPath, resultsMap, emptyResults) {
      original(resultsPath, resultsMap, emptyResults);
      var section = searchBox.searchIndex;
      if (!emptyResults || !entries || (section !== 0 && section !== 10)) return;
      window.searchData = toSearchData(resultsPath);
      original(resultsPath, resultsMap, false);
    };
  });
})();
