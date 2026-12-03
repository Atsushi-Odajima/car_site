# -*- coding: utf-8 -*-
"""Translates an HTML document with a source-string dictionary (gettext style).

The English page stays the single source. Every visible string (text nodes and a
few attributes) is looked up in a dictionary keyed by the English text; a string
that is neither translated nor listed as "keep as is" is reported, so nothing is
left untranslated by accident. Markup, scripts and styles pass through untouched.

Standard library only. Used by tools/build_site.py.
"""
import re
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"script", "style", "svg"}                     # subtrees copied verbatim
ATTRS = ("alt", "aria-label", "placeholder", "title", "data-label")
WS = re.compile(r"\s+")
LETTER = re.compile(r"[A-Za-z]")
ENTITY = re.compile(r"&#?\w+;")


def norm(s):
    return WS.sub(" ", s).strip()


class Node:
    __slots__ = ("kind", "tag", "raw", "attrs", "children", "end")

    def __init__(self, kind, tag=None, raw="", attrs=None):
        self.kind = kind            # "el" | "text" | "raw"
        self.tag = tag
        self.raw = raw              # start tag text, text content, or raw markup
        self.attrs = attrs or []
        self.children = []
        self.end = ""

    def html(self):
        if self.kind != "el":
            return self.raw
        return self.raw + "".join(c.html() for c in self.children) + self.end

    def inner(self):
        return "".join(c.html() for c in self.children)


class _Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = Node("el", "#root")
        self.stack = [self.root]

    def _add(self, node):
        self.stack[-1].children.append(node)

    def handle_starttag(self, tag, attrs):
        n = Node("el", tag, self.get_starttag_text(), attrs)
        self._add(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self._add(Node("el", tag, self.get_starttag_text(), attrs))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack[i].end = "</%s>" % tag
                del self.stack[i:]
                return
        raise ValueError("unmatched </%s> at line %d" % (tag, self.getpos()[0]))

    def handle_data(self, data):
        self._add(Node("text", raw=data))

    def handle_entityref(self, name):
        self._add(Node("text", raw="&%s;" % name))

    def handle_charref(self, name):
        self._add(Node("text", raw="&#%s;" % name))

    def handle_comment(self, data):
        self._add(Node("raw", raw="<!--%s-->" % data))

    def handle_decl(self, decl):
        self._add(Node("raw", raw="<!%s>" % decl))


def parse(source):
    b = _Builder()
    b.feed(source)
    b.close()
    if len(b.stack) != 1:
        raise ValueError("unclosed <%s>" % b.stack[-1].tag)
    _merge_text(b.root)
    return b.root


def _merge_text(node):
    out = []
    for c in node.children:
        if c.kind == "text" and out and out[-1].kind == "text":
            out[-1].raw += c.raw
        else:
            out.append(c)
            if c.kind == "el":
                _merge_text(c)
    node.children = out


class Translator:
    def __init__(self, table, keep):
        self.table = table
        self.keep = set(keep)
        self.missing = []        # (kind, string)
        self.used = set()

    # -- lookups ------------------------------------------------------------
    def lookup(self, key, kind):
        if key in self.table:
            self.used.add(key)
            return self.table[key]
        if key in self.keep or not LETTER.search(ENTITY.sub("", key)):
            self.used.add(key)
            return None
        self.missing.append((kind, key))
        return None

    def _attr(self, node):
        raw = node.raw
        for name, value in node.attrs:
            is_meta = node.tag == "meta" and name == "content" and any(
                a == "name" and v in ("description",) or a == "property" and v in ("og:title", "og:description")
                for a, v in node.attrs)
            if not value or not (name in ATTRS or is_meta):
                continue
            key = norm(value)
            new = self.lookup(key, "@" + name)
            if new is None:
                continue
            pat = re.compile(r'(\s%s\s*=\s*)(["\'])(.*?)\2' % re.escape(name), re.S | re.I)
            m = pat.search(raw)
            if not m:
                raise ValueError("cannot rewrite attribute %s in %s" % (name, raw))
            q = m.group(2)
            esc = new.replace("&", "&amp;").replace(q, "&quot;" if q == '"' else "&#39;").replace("<", "&lt;")
            raw = raw[:m.start()] + m.group(1) + q + esc + q + raw[m.end():]
        node.raw = raw

    def walk(self, node):
        if node.kind != "el":
            return
        if node.tag in SKIP:
            return
        if node.tag != "#root":
            self._attr(node)
            if any(a == "translate" and v == "no" for a, v in node.attrs):
                return
        has_el = any(c.kind == "el" for c in node.children)
        has_text = any(c.kind == "text" and c.raw.strip() for c in node.children)
        if has_el and has_text:
            key = norm(node.inner())
            if key in self.table:
                self.used.add(key)
                node.children = [Node("raw", raw=self.table[key])]
                return
        for c in node.children:
            if c.kind == "text":
                key = norm(c.raw)
                if not key:
                    continue
                new = self.lookup(key, "text")
                if new is not None:
                    lead = c.raw[:len(c.raw) - len(c.raw.lstrip())]
                    tail = c.raw[len(c.raw.rstrip()):]
                    c.raw = lead + new + tail
            else:
                self.walk(c)


def strings(root):
    """All candidate strings of a document, in order: (kind, key). For dumps."""
    out = []

    def walk(node):
        if node.kind != "el" or node.tag in SKIP:
            return
        for name, value in node.attrs:
            is_meta = node.tag == "meta" and name == "content"
            if value and (name in ATTRS or is_meta):
                out.append(("@" + name, norm(value)))
        has_el = any(c.kind == "el" for c in node.children)
        has_text = any(c.kind == "text" and c.raw.strip() for c in node.children)
        if has_el and has_text and node.tag != "#root":
            out.append(("mixed", norm(node.inner())))
        for c in node.children:
            if c.kind == "text":
                if norm(c.raw):
                    out.append(("text", norm(c.raw)))
            else:
                walk(c)
    walk(root)
    return out
