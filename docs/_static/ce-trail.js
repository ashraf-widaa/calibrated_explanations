/* Side trips: a reader follows a link in the text to a page of another section,
   reads it and goes back.
   - The left sidebar and the top bar keep marking the main page, where the trip began.
   - The right sidebar lists the pages of the trip. Narrow screens get a "Back to" button.
   - Going back returns to the link that was followed.
   Sidebar, top bar, card, breadcrumb and previous/next links are ordinary navigation and end the trip.
   The trip is kept in sessionStorage, for this browser tab only. Without it, links work as usual. */
(() => {
  "use strict";
  const KEY = "ce-trail";
  const store = {
    get() { try { return JSON.parse(sessionStorage.getItem(KEY)) || { pages: [] }; } catch { return { pages: [] }; } },
    set(value) { try { sessionStorage.setItem(KEY, JSON.stringify(value)); } catch { /* no storage: no trips */ } },
  };
  const clean = (path) => path.replace(/index\.html$/, "");
  const pathOf = (link) => clean(new URL(link.href, location.href).pathname);
  const here = clean(location.pathname);

  document.addEventListener("DOMContentLoaded", () => {
    const article = document.querySelector("#furo-main-content, article[role=main], .content article");
    const tree = document.querySelector(".sidebar-tree");
    if (!article || !tree) return;
    const inTree = (path) => [...tree.querySelectorAll("a.reference.internal")].find((link) => pathOf(link) === path)?.closest("li");
    const title = inTree(here)?.querySelector("a").textContent.trim()
      || article.querySelector("h1")?.firstChild?.textContent.trim() || document.title;
    const sectionOf = (path) => inTree(path)?.closest(".toctree-l1");
    const textLinks = [...article.querySelectorAll("a[href]")];

    // Where are we in the trip? A page outside it ends the trip.
    const saved = store.get();
    const position = saved.pages.findIndex((page) => page.path === here);
    const pages = position < 0 ? [] : saved.pages.slice(0, position + 1);
    const back = saved.back === here && pages.length ? pages[position].link : undefined;
    if (pages.length) pages[position].title = title;
    store.set({ pages: pages.length > 1 ? pages : [] });

    // Start or extend a trip.
    article.addEventListener("click", (event) => {
      const link = event.target.closest("a[href]");
      if (!link || event.defaultPrevented || event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      if (link.target === "_blank" || link.closest(".sd-card, .ce-stages, .ce-otp, .headerlink")) return;
      const url = new URL(link.href, location.href);
      const path = clean(url.pathname);
      if (url.origin !== location.origin || path === here || !/(\/|\.html)$/.test(url.pathname)) return;
      const active = pages.length > 1;
      const main = inTree(here);
      if (!active && (!main || here === clean(pathOf(tree.querySelector("a"))) || sectionOf(path) === main.closest(".toctree-l1"))) return;
      const trip = active ? pages.map((page) => ({ ...page })) : [{ path: here, title }];
      trip[trip.length - 1].link = textLinks.indexOf(link);
      const known = trip.findIndex((page) => page.path === path);
      if (known < 0) trip.push({ path, title: link.textContent.trim() });
      store.set({ pages: trip });
    });

    // Back from a trip: show the link that was followed.
    if (back !== undefined && textLinks[back]) {
      const link = textLinks[back];
      const show = () => link.scrollIntoView({ block: "center", behavior: "instant" });
      show();
      window.addEventListener("load", show, { once: true });
      link.focus({ preventScroll: true });
      link.classList.add("ce-was-here");
    }
    if (pages.length < 2) return;

    // Mark the main page instead of the visited one.
    document.documentElement.classList.add("ce-trip");
    tree.querySelectorAll(".current > input").forEach((box) => { box.checked = false; });
    const main = inTree(pages[0].path);
    const section = main?.closest(".toctree-l1");
    main?.classList.add("ce-main-page");
    section?.classList.add("ce-main-section");
    for (let item = main; item && item !== tree; item = item.parentElement) {
      if (item.matches("li")) item.querySelector(":scope > input")?.setAttribute("checked", "");
      if (item.matches("li") && item.querySelector(":scope > input")) item.querySelector(":scope > input").checked = true;
    }
    const sectionPath = section && pathOf(section.querySelector("a"));
    document.querySelectorAll(".ce-bar-tabs a").forEach((tab) => {
      tab.classList.toggle("ce-main-tab", pathOf(tab) === sectionPath);
    });

    const goBack = (index) => store.set({ pages, back: pages[index].path });
    const make = (tag, className, text) => {
      const element = document.createElement(tag);
      if (className) element.className = className;
      if (text) element.textContent = text;
      return element;
    };
    const linkTo = (index, className, text) => {
      const link = make("a", className, text);
      link.href = pages[index].path;
      link.addEventListener("click", (event) => { if (!event.ctrlKey && !event.metaKey) goBack(index); });
      return link;
    };

    const box = make("nav", "ce-trail");
    box.setAttribute("aria-label", "Way back to your main page");
    box.append(linkTo(0, "ce-trail-back", `Back to ${pages[0].title}`), make("p", "", "Pages you followed"));
    const list = make("ol");
    pages.forEach((page, index) => {
      const item = make("li");
      if (index === pages.length - 1) {
        item.setAttribute("aria-current", "page");
        item.append(make("span", "", page.title), make("small", "", "You are here"));
      } else {
        item.append(linkTo(index, "", page.title));
        if (!index) item.append(make("small", "", "Main page"));
      }
      list.append(item);
    });
    const stay = make("button", "", "Stay here instead");
    stay.type = "button";
    stay.title = "Make this your main page";
    stay.addEventListener("click", () => { store.set({ pages: [] }); location.reload(); });
    box.append(list, stay);
    document.querySelector(".toc-drawer")?.prepend(box);
    document.body.append(linkTo(0, "ce-trail-pill", `Back to ${pages[0].title}`));
  });
})();
