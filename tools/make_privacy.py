#!/usr/bin/env python3
"""Regenerates the text of privacy.html from the app's docs/privacy.md.

Usage: python3 tools/make_privacy.py [path/to/privacy.md]
Default source: ../../notes/docs/privacy.md (the app repo next to this one).
Only the part between <main ...> and </main> is replaced; head, header and footer stay as they are.
"""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from md2html import convert
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', '..', 'notes', 'docs', 'privacy.md')
page = os.path.join(here, '..', 'privacy.html')
body = convert(open(src, encoding='utf-8').read()).replace('<p><em>Last updated', '<p class="meta"><em>Last updated', 1)
html = open(page, encoding='utf-8').read()
start = '<main id="main"><div class="wrap page">\n'
a = html.index(start) + len(start)
b = html.index('\n</div></main>')
open(page, 'w', encoding='utf-8').write(html[:a] + body + html[b:])
