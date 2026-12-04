#!/usr/bin/env python3
"""Builds the style guide's Accessibility tabs from a11y/*.md.

Each a11y/<section-id>.md mirrors the Accessibility part of that component's
README in the master design system (Claude Design). Edit the master first,
copy the text into the matching .md here, then run:

    python3 tools/build_a11y.py

It rewrites the block between <!-- a11y:start --> and <!-- a11y:end --> in index.html.
"""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'a11y'); PAGE = os.path.join(ROOT, 'index.html')

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', lambda m: '<code>' + m.group(1) + '</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    def link(m):
        href = m.group(2)
        if href.endswith('Accessibility.md'): href = '#accessibility'
        return '<a class="cc-link cc-link--inline" href="' + href + '">' + m.group(1) + '</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)

def convert(md):
    out, lst, code, buf = [], False, None, []
    def close_list():
        nonlocal lst
        if lst: out.append('</ul>'); lst = False
    for line in md.splitlines():
        if code is not None:
            if line.startswith('```'): out.append('<pre data-sg-a11y-code>' + html.escape('\n'.join(code)) + '</pre>'); code = None
            else: code.append(line)
            continue
        if line.startswith('```'): close_list(); code = []; continue
        s = line.strip()
        if not s: close_list(); continue
        if s.startswith('## '): close_list(); continue  # the tab is the heading
        m = re.match(r'^(#{3,4}) (.+)$', s)
        if m: close_list(); out.append('<h3>' + inline(m.group(2)) + '</h3>'); continue
        m = re.match(r'^\*\*([^*]+)\*\*(.*)$', s)
        if m and not s.startswith('- '):
            close_list(); rest = inline(m.group(2)).strip()
            out.append('<h3>' + inline(m.group(1)) + (' <span class="sg-a11y__sub">' + rest + '</span>' if rest else '') + '</h3>'); continue
        if s.startswith('- '):
            if not lst: out.append('<ul>'); lst = True
            out.append('<li>' + inline(s[2:]) + '</li>'); continue
        close_list(); out.append('<p>' + inline(s) + '</p>')
    close_list()
    return '\n'.join(out)

def main():
    page = open(PAGE, encoding='utf-8').read()
    a, b = '<!-- a11y:start -->', '<!-- a11y:end -->'
    if a not in page or b not in page: sys.exit('index.html has no a11y markers')
    parts = []
    for f in sorted(os.listdir(SRC)):
        if f.endswith('.md'):
            sid = f[:-3]
            parts.append('<template data-sg-a11y="' + sid + '">\n' + convert(open(os.path.join(SRC, f), encoding='utf-8').read()) + '\n</template>')
    block = a + '\n<!-- Built by tools/build_a11y.py from a11y/*.md. Edit those files, not this block. -->\n' + '\n'.join(parts) + '\n' + b
    page = page[:page.index(a)] + block + page[page.index(b) + len(b):]
    open(PAGE, 'w', encoding='utf-8').write(page)
    print('Accessibility tabs built for', len(parts), 'sections')

if __name__ == '__main__': main()
