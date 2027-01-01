"""Documentation-only directives for the redesigned CE documentation.

``ce-flow``      a responsive, text-based process figure (no image, no JavaScript)
``ce-stages``    the six-step navigator on the Functional Implementation pages
``ce-explorer``  an explorer rendered from one JSON inventory in ``docs/_data``

Everything is written as static HTML at build time, so each element is readable
without JavaScript. ``_static/ce-explorer.js`` only adds selection on top.
"""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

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
    """Escape text and turn `code` into <code>."""
    parts = escape(text, quote=False).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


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
        node["kind"] = "stages"
        node["current"] = int(self.arguments[0]) if self.arguments else 0
        return [node]


class CeExplorer(SphinxDirective):
    """Render an explorer from ``docs/_data/<name>.json``."""

    required_arguments = 1

    def run(self):
        path = Path(self.env.srcdir) / "_data" / f"{self.arguments[0]}.json"
        self.env.note_dependency(str(path))
        node = CePlaceholder()
        node["kind"] = "explorer"
        node["data"] = json.loads(path.read_text(encoding="utf-8"))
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


def _detail_html(app, docname, data, item):
    categories = {c["id"]: c["label"] for c in data["categories"]}
    out = [
        f'<details class="ce-x-detail" id="{data["id"]}-{item["id"]}" data-item="{item["id"]}">',
        f'<summary><span class="ce-x-name">{escape(item["name"])}</span>'
        f'<span class="ce-badge ce-c-{item["category"]}">{escape(categories[item["category"]])}</span></summary>',
        f'<p class="ce-x-purpose">{_inline(item["purpose"])}</p><dl>',
    ]
    for key, label in data["fields"]:
        value = item.get(key)
        if value is None:
            continue
        if isinstance(value, dict):
            names = {o["id"]: o["label"] for s in data["selectors"] for o in s["options"]}
            rows = "".join(
                f'<li data-when="{k}"><b>{escape(names[k])}:</b> {_inline(v)}</li>'
                for k, v in value.items()
            )
            out.append(f"<dt>{escape(label)}</dt><dd><ul>{rows}</ul></dd>")
        else:
            out.append(f"<dt>{escape(label)}</dt><dd>{_inline(value)}</dd>")
    out.append("</dl>")
    if item.get("links"):
        links = "".join(
            f'<li><span>{escape(kind)}</span><a href="{_uri(app, docname, target)}">{escape(text)}</a></li>'
            for kind, text, target in item["links"]
        )
        out.append(f'<ul class="ce-x-links">{links}</ul>')
    return "".join(out) + "</details>"


def _explorer_html(app, docname, data):
    xid = data["id"]
    out = [
        f'<section class="ce-x" id="{xid}" data-ce-explorer aria-label="{escape(data["title"])}">'
    ]
    out.append('<div class="ce-x-controls">')
    for selector in data["selectors"]:
        out.append(
            f'<fieldset data-selector="{selector["id"]}"><legend>{escape(selector["label"])}</legend>'
        )
        for index, option in enumerate(selector["options"]):
            checked = " checked" if index == 0 else ""
            out.append(
                f'<label><input type="radio" name="{xid}-{selector["id"]}" value="{option["id"]}"{checked}>'
                f"<span>{escape(option['label'])}</span></label>"
            )
        out.append("</fieldset>")
    out.append("</div>")
    out.append('<ul class="ce-x-legend">')
    for category in data["categories"]:
        out.append(
            f'<li><span class="ce-key ce-c-{category["id"]}" aria-hidden="true"></span>{escape(category["label"])}</li>'
        )
    out.append(
        '<li class="ce-x-offkey"><span class="ce-key ce-key-off" aria-hidden="true"></span>Not used by this selection</li></ul>'
    )
    out.append('<div class="ce-x-body"><div class="ce-x-map">')
    for group in data["groups"]:
        side = " ce-x-group--half" if group.get("half") else ""
        cross = " ce-x-group--cross" if group.get("cross") else ""
        out.append(f'<div class="ce-x-group{side}{cross}"><p class="ce-x-title">')
        if group.get("number"):
            out.append(f'<span class="ce-x-n">{escape(group["number"])}</span>')
        name = escape(group["name"])
        if group.get("page"):
            name = f'<a href="{_uri(app, docname, group["page"])}">{name}</a>'
        out.append(f"{name}</p>")
        if group.get("note"):
            out.append(f'<p class="ce-x-note">{_inline(group["note"])}</p>')
        out.append('<div class="ce-x-nodes">')
        for item in data["items"]:
            if item["group"] != group["id"]:
                continue
            when = " ".join(item["when"]) if "when" in item else ""
            out.append(
                f'<a class="ce-x-node ce-c-{item["category"]}" href="#{xid}-{item["id"]}" '
                f'data-item="{item["id"]}" data-when="{when}">{escape(item["name"])}</a>'
            )
        out.append("</div></div>")
    out.append('</div><div class="ce-x-panel"><p class="ce-x-panel-label">Selected component</p>')
    out.extend(_detail_html(app, docname, data, item) for item in data["items"])
    out.append(f'</div></div><p class="ce-x-foot">{_inline(data["footnote"])}</p></section>')
    return "".join(out)


def _resolve(app, doctree, docname):
    for node in list(doctree.findall(CePlaceholder)):
        if app.builder.format != "html":
            node.replace_self([])
            continue
        if node["kind"] == "stages":
            html = _stages_html(app, docname, node["current"])
        else:
            html = _explorer_html(app, docname, node["data"])
        node.replace_self(nodes.raw("", html, format="html"))


def setup(app):
    app.add_node(CePlaceholder)
    app.add_directive("ce-flow", CeFlow)
    app.add_directive("ce-stages", CeStages)
    app.add_directive("ce-explorer", CeExplorer)
    app.connect("doctree-resolved", _resolve)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
