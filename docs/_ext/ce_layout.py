"""Documentation-only layout helpers for the redesigned CE documentation.

``ce-flow``      a responsive, text-based process figure (no image, no JavaScript)
``ce-stages``    the six-step navigator on the Functional Implementation pages
page frame       top-bar sections and the "On this page" menu, both taken from the
                 Sphinx navigation so that no page list is written twice

Everything is static HTML written at build time. ``_static/ce-frame.js`` only adds
closing behaviour and the name of the section being read.
"""

from __future__ import annotations

import re
from html import escape

from bs4 import BeautifulSoup
from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective

logger = logging.getLogger(__name__)

STAGES = [
    ("model-and-data-preparation", "Model and Data Preparation"),
    ("calibration", "Calibration"),
    ("prediction", "Prediction"),
    ("explanation", "Explanation"),
    ("result-inspection-and-refinement", "Result Inspection and Refinement"),
    ("output-handling-and-integration", "Output Handling and Integration Interfaces"),
]
STAGE_DIR = "software/functional-implementation"
FLOW_KINDS = {"data", "model", "core", "optional", "support", "output"}


class CePlaceholder(nodes.General, nodes.Element):
    """Replaced by raw HTML once every page location is known."""


def _inline(text: str) -> str:
    """Escape text and turn `code` into <code>. Long class names may break between words."""
    parts = escape(text, quote=False).split("`")
    return "".join(
        "<code>" + re.sub("(?<=[a-z])(?=[A-Z])", "<wbr>", p) + "</code>" if i % 2 else p
        for i, p in enumerate(parts)
    )


class CeFlow(SphinxDirective):
    """Render steps (one per line); ``||`` separates parallel items in a step."""

    has_content = True
    option_spec = {"caption": directives.unchanged_required, "label": directives.unchanged}

    def run(self):
        steps = []
        for line in self.content:
            if not line.strip():
                continue
            items = []
            for raw in line.split("||"):
                kind, _, rest = raw.strip().partition(":")
                title, _, text = rest.partition("|")
                if kind.strip() not in FLOW_KINDS:
                    raise self.error(
                        f"ce-flow: unknown kind {kind!r}; use one of {sorted(FLOW_KINDS)}"
                    )
                items.append((kind.strip(), title.strip(), text.strip()))
            steps.append(items)
        html = ['<figure class="ce-flowfig"><ol class="ce-steps">']
        for items in steps:
            cls = " ce-step--parallel" if len(items) > 1 else ""
            html.append(f'<li class="ce-step{cls}">')
            for kind, title, text in items:
                body = f"<span>{_inline(text)}</span>" if text else ""
                html.append(
                    f'<div class="ce-node ce-k-{kind}"><strong>{_inline(title)}</strong>{body}</div>'
                )
            html.append("</li>")
        html.append("</ol>")
        if "caption" in self.options:
            html.append(f"<figcaption>{_inline(self.options['caption'])}</figcaption>")
        html.append("</figure>")
        return [nodes.raw("", "".join(html), format="html")]


class CeStages(SphinxDirective):
    """Show the six lifecycle stages with the current one marked."""

    optional_arguments = 1

    def run(self):
        node = CePlaceholder()
        node["current"] = int(self.arguments[0]) if self.arguments else 0
        return [node]


def _uri(app, docname: str, target: str) -> str:
    if target.startswith("http"):
        return target
    page, _, anchor = target.partition("#")
    if page not in app.env.all_docs:
        logger.warning("ce-layout: unknown page %r", page, location=docname)
        return "#"
    uri = app.builder.get_relative_uri(docname, page)
    return f"{uri}#{anchor}" if anchor else uri


def _stages_html(app, docname, current):
    out = ['<nav class="ce-stages" aria-label="Lifecycle stages"><ol>']
    for number, (slug, title) in enumerate(STAGES, 1):
        mark = ' aria-current="step"' if number == current else ""
        href = _uri(app, docname, f"{STAGE_DIR}/{slug}")
        out.append(f'<li{mark}><a href="{href}"><span>{number}</span>{escape(title)}</a></li>')
    return "".join(out) + "</ol></nav>"


def _resolve(app, doctree, docname):
    for node in list(doctree.findall(CePlaceholder)):
        if app.builder.format != "html":
            node.replace_self([])
            continue
        html = _stages_html(app, docname, node["current"])
        node.replace_self(nodes.raw("", html, format="html"))


def _on_this_page(toc_html: str, title: str) -> tuple[str, str]:
    """Return the contents menu for narrow screens and the right column for wide ones.

    Both start with the page title and list every section and subsection.
    """
    root = BeautifulSoup(toc_html or "", "html.parser").find("ul")
    first = root.find("li", recursive=False) if root else None
    sections = first.find("ul", recursive=False) if first else None
    if sections is None:
        return "", ""
    for deep in sections.select(":scope > li > ul > li > ul"):
        deep.decompose()
    links = f'<a class="ce-page-title" href="#">{title}</a>{sections}'
    return (
        '<details class="ce-otp"><summary><span class="ce-otp-label">On this page</span>'
        '<span class="ce-otp-now" aria-hidden="true"></span></summary>'
        f'<nav aria-label="On this page">{links}</nav></details>',
        f'<nav class="ce-toc" aria-label="On this page"><p>On this page</p>{links}</nav>',
    )


def _page_frame(app, pagename, templatename, context, doctree):
    """Runs after Furo has prepared its navigation tree."""
    if app.builder.format != "html":
        return
    tree = BeautifulSoup(str(context.get("furo_navigation_tree", "")), "html.parser")
    context["ce_sections"] = [
        {
            "title": item.a.get_text(),
            "url": item.a["href"],
            "current": "current" in item.get("class", []),
        }
        for item in tree.select("li.toctree-l1")
        if "external" not in item.a.get("class", []) and not item.find_previous("p", "caption")
    ]
    if pagename != app.config.root_doc and context.get("body"):
        menu, column = _on_this_page(context.get("toc", ""), context.get("title", ""))
        context["ce_toc"] = column
        if menu:
            context["body"] = context["body"].replace("</h1>", f"</h1>{menu}", 1)


def setup(app):
    app.add_node(CePlaceholder)
    app.add_directive("ce-flow", CeFlow)
    app.add_directive("ce-stages", CeStages)
    app.connect("doctree-resolved", _resolve)
    app.connect("html-page-context", _page_frame, priority=900)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
