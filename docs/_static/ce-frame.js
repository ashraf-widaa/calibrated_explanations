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

    const menu = document.querySelector(".ce-otp");
    if (!menu) return;
    const now = menu.querySelector(".ce-otp-now");
    const entries = [...menu.querySelectorAll("a[href^='#']")]
      .map((link) => ({ link, target: document.getElementById(decodeURIComponent(link.hash.slice(1))) }))
      .filter((entry) => entry.target);
    menu.addEventListener("click", (event) => { if (event.target.closest("a")) menu.open = false; });
    document.addEventListener("click", (event) => { if (!menu.contains(event.target)) menu.open = false; });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
    });
    let waiting = false;
    const update = () => {
      waiting = false;
      const line = menu.querySelector("summary").getBoundingClientRect().bottom + 80;
      const current = entries.filter((entry) => entry.target.getBoundingClientRect().top <= line).pop();
      entries.forEach((entry) => entry.link.removeAttribute("aria-current"));
      if (current) current.link.setAttribute("aria-current", "location");
      now.textContent = current ? current.link.textContent : "";
    };
    window.addEventListener("scroll", () => {
      if (!waiting) { waiting = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  });
})();
