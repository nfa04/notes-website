import re, html, sys
def inline(s):
    out = []
    # split on code spans first
    parts = re.split(r'(`[^`]+`)', s)
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) > 1:
            out.append('<code>' + html.escape(p[1:-1]) + '</code>'); continue
        p = html.escape(p, quote=False)
        p = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', p)
        p = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', p)
        p = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', p)
        def link(m):
            u = m.group(0); t = ''
            while u and u[-1] in '.,;:)': t = u[-1] + t; u = u[:-1]
            return '<a href="%s">%s</a>%s' % (u, u, t)
        p = re.sub(r'(?<!href=")(?<![>/\w])https?://[^\s<]+', link, p)
        p = re.sub(r'(?<![\w.@/])([\w.+-]+@[\w-]+\.[\w.]+[\w])', r'<a href="mailto:\1">\1</a>', p)
        out.append(p)
    return ''.join(out)
def convert(md):
    lines = md.split('\n'); out = []; i = 0; title = ''; first = True
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        m = re.match(r'(#{1,3}) (.*)', l)
        if m:
            n = len(m.group(1)); out.append('<h%d>%s</h%d>' % (n, inline(m.group(2)), n)); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split(' | ')]) if False else rows.append([c.strip() for c in re.split(r'(?<!\\)\|', lines[i].strip()[1:-1])]); i += 1
            head = rows[0]; body = rows[2:]
            t = '<div class="table-wrap"><table>\n<thead><tr>' + ''.join('<th>%s</th>' % inline(c) for c in head) + '</tr></thead>\n<tbody>\n'
            for r in body: t += '<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>\n'
            out.append(t + '</tbody></table></div>'); continue
        if re.match(r'\s*([-*]|\d+\.) ', l):
            ordered = bool(re.match(r'\s*\d+\.', l)); tag = 'ol' if ordered else 'ul'; items = []
            while i < len(lines) and re.match(r'\s*([-*]|\d+\.) ', lines[i]):
                cur = re.sub(r'^\s*([-*]|\d+\.) ', '', lines[i]); i += 1
                while i < len(lines) and lines[i].startswith('  ') and lines[i].strip():
                    cur += ' ' + lines[i].strip(); i += 1
                items.append(cur)
            out.append('<%s>\n' % tag + ''.join('<li>%s</li>\n' % inline(x) for x in items) + '</%s>' % tag); continue
        para = [l]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'(#|\||\s*([-*]|\d+\.) )', lines[i]):
            para.append(lines[i]); i += 1
        out.append('<p>%s</p>' % inline(' '.join(para)))
    return '\n'.join(out)
if __name__ == '__main__':
    print(convert(open(sys.argv[1]).read()))
