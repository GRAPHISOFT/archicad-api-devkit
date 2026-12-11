// Adds the "GDL Center" root node to the Doxygen navigation tree (loaded after navtreedata.js).
(function () {
  if (typeof NAVTREE === "undefined" || NAVTREE.some(function (n) { return n[0] === "GDL Center"; })) return;
  NAVTREE.push(["GDL Center", "gdl/index.html", [
    ["GDL Docs", "gdl/docs/reference-guide/gdl-guide/index.html", null],
    ["Learning", "gdl/learning/basics/about-gdl/index.html", null],
    ["Tips & Tricks", "gdl/tips-and-tricks/tips-tricks/index.html", null]
  ]]);
})();
