/* Selection for the static explorers written by docs/_ext/ce_layout.py.
   Without JavaScript the map links to the full, expandable list of components. */
(function () {
  "use strict";
  function start(root) {
    var nodes = Array.prototype.slice.call(root.querySelectorAll(".ce-x-node"));
    var details = Array.prototype.slice.call(root.querySelectorAll(".ce-x-detail"));
    var panel = root.querySelector(".ce-x-panel");
    var radios = Array.prototype.slice.call(root.querySelectorAll("input[type=radio]"));
    root.classList.add("ce-x--live");
    panel.setAttribute("aria-live", "polite");

    function chosen() {
      return radios.filter(function (r) { return r.checked; }).map(function (r) { return r.value; });
    }
    /* "a|b c" means: (a or b) and c must match the current selection. */
    function applies(rule, picks) {
      return !rule || rule.split(" ").every(function (part) {
        return part.split("|").some(function (id) { return picks.indexOf(id) !== -1; });
      });
    }
    function refresh() {
      var picks = chosen();
      nodes.forEach(function (n) {
        var on = applies(n.dataset.when, picks);
        n.classList.toggle("is-off", !on);
        n.setAttribute("aria-description", on ? "" : "Not used by the current selection");
      });
      Array.prototype.forEach.call(panel.querySelectorAll("li[data-when]"), function (li) {
        li.classList.toggle("is-pick", picks.indexOf(li.dataset.when) !== -1);
      });
    }
    function select(id, scroll) {
      nodes.forEach(function (n) {
        var on = n.dataset.item === id;
        n.classList.toggle("is-selected", on);
        n.setAttribute("aria-pressed", String(on));
      });
      details.forEach(function (d) {
        var on = d.dataset.item === id;
        d.hidden = !on;
        d.open = on;
      });
      if (scroll && window.matchMedia("(max-width: 62em)").matches) {
        panel.scrollIntoView({ block: "start" });
      }
    }
    nodes.forEach(function (n, i) {
      n.setAttribute("role", "button");
      n.addEventListener("click", function (e) { e.preventDefault(); select(n.dataset.item, true); });
      n.addEventListener("keydown", function (e) {
        var step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (e.key === " ") { e.preventDefault(); select(n.dataset.item, true); }
        if (step) { e.preventDefault(); nodes[(i + step + nodes.length) % nodes.length].focus(); }
      });
    });
    /* In the live view the summary is a heading, so it must not collapse the panel. */
    details.forEach(function (d) {
      var s = d.querySelector("summary");
      s.setAttribute("tabindex", "-1");
      s.addEventListener("click", function (e) { e.preventDefault(); });
    });
    radios.forEach(function (r) { r.addEventListener("change", refresh); });
    var wanted = window.location.hash.slice(1).replace(root.id + "-", "");
    var first = nodes.some(function (n) { return n.dataset.item === wanted; }) ? wanted : nodes[0].dataset.item;
    select(first, false);
    refresh();
  }
  document.addEventListener("DOMContentLoaded", function () {
    Array.prototype.forEach.call(document.querySelectorAll("[data-ce-explorer]"), start);
  });
})();
