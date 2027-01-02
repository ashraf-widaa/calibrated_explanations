/* Page frame: mobile menu button and the "On this page" menu. Both work as plain HTML without this file. */
(() => {
  "use strict";
  document.addEventListener("DOMContentLoaded", () => {
    const toggle = document.getElementById("__navigation");
    const button = document.querySelector("button.ce-bar-menu");
    if (toggle && button) {
      const sync = () => {
        button.setAttribute("aria-expanded", String(toggle.checked));
        document.documentElement.classList.toggle("ce-menu-open", toggle.checked);
      };
      button.addEventListener("click", () => {
        toggle.checked = !toggle.checked;
        sync();
        if (toggle.checked) document.querySelector(".sidebar-search, .sidebar-tree a")?.focus({ preventScroll: true });
      });
      toggle.addEventListener("change", sync);
      document.addEventListener("keydown", (event) => {
        if (event.key !== "Escape" || !toggle.checked) return;
        toggle.checked = false;
        sync();
        button.focus();
      });
    }

    const more = document.querySelector(".ce-bar-more");
    if (more) {
      document.addEventListener("click", (event) => { if (!more.contains(event.target)) more.open = false; });
      document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && more.open) { more.open = false; more.querySelector("summary").focus(); }
      });
    }

    // Show the current page in the left column when the list is long.
    const here = document.querySelector(".sidebar-tree .current-page > a");
    const list = document.querySelector(".sidebar-scroll");
    if (here && list) {
      const offset = here.getBoundingClientRect().top - list.getBoundingClientRect().top;
      if (offset > list.clientHeight - 60) list.scrollTop += offset - list.clientHeight / 3;
    }

    const menu = document.querySelector(".ce-otp");
    const column = document.querySelector(".ce-toc");
    if (!menu || !column) return;
    const summary = menu.querySelector("summary");
    const now = menu.querySelector(".ce-otp-now");
    const scroller = column.closest(".toc-drawer");
    const title = column.querySelector(".ce-page-title").textContent;
    // Each entry holds the same link in the menu and in the right column.
    const columnLinks = column.querySelectorAll("a");
    const entries = [...menu.querySelectorAll("nav a")]
      .map((link, i) => ({
        links: [link, columnLinks[i]],
        target: link.hash ? document.getElementById(decodeURIComponent(link.hash.slice(1))) : document.body,
      }))
      .filter((entry) => entry.target);

    menu.addEventListener("click", (event) => { if (event.target.closest("a")) menu.open = false; });
    document.addEventListener("click", (event) => { if (!menu.contains(event.target)) menu.open = false; });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menu.open) { menu.open = false; summary.focus(); }
    });

    let waiting = false;
    let last = null;
    const update = () => {
      waiting = false;
      const bar = document.querySelector(".ce-bar").getBoundingClientRect().bottom;
      const line = bar + (menu.offsetParent ? summary.offsetHeight : 0) + 90;
      const atEnd = window.scrollY > 0
        && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
      const passed = entries.filter((entry) => entry.target === document.body
        || entry.target.getBoundingClientRect().top <= line);
      // The last sections can be too short to reach the top, so the end of the page marks the last one.
      const current = atEnd ? entries[entries.length - 1] : passed[passed.length - 1];
      if (current === last) return;
      if (last) last.links.forEach((link) => link.removeAttribute("aria-current"));
      current.links.forEach((link) => link.setAttribute("aria-current", "location"));
      last = current;
      now.textContent = current === entries[0] ? title : current.links[0].textContent;
      const link = current.links[1];
      if (link.offsetTop < scroller.scrollTop + 40 || link.offsetTop > scroller.scrollTop + scroller.clientHeight - 60) {
        scroller.scrollTop = link.offsetTop - scroller.clientHeight / 2;
      }
    };
    const schedule = () => {
      if (!waiting) { waiting = true; requestAnimationFrame(update); }
    };
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    update();
  });
})();
