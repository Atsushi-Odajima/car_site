#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generates the pages that are derived from a single source.

    python3 tools/build_site.py

  dealer-guide/index.html, ja/dealer-guide/index.html   from tools/guide_content.py

The output is committed: the site is served as plain files (no build on the host).
Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guide_render  # noqa: E402

SITE_ORIGIN = "https://samuraiautoexport.net"   # canonical host, no trailing slash


def main():
    rep = guide_render.build(SITE_ORIGIN)
    for lang, r in rep.items():
        print("guide %s: %s  (%d FAQ, %d CTA, %d bytes)" % (lang, r["file"], r["faq"], r["cta"], r["bytes"]))
        if r["faq"] != 38:
            sys.exit("FAQ count is %d, expected 38" % r["faq"])


if __name__ == "__main__":
    main()
