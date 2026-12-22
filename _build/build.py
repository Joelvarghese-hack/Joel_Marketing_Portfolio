#!/usr/bin/env python3
"""Build the site: pages to the repo root, one stylesheet and one script to assets/, then check every local reference."""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(HERE)
sys.path.insert(0, HERE)

import b_home, b_work, b_svc, b_misc  # noqa: E402

REF = re.compile(r'\s(src|href|data-src|data-small|poster|data-street|data-window|srcset)="([^"]+)"')


def refs(html_text):
    for m in REF.finditer(html_text):
        parts = m.group(2).split(',') if m.group(1) == 'srcset' else [m.group(2)]
        for part in parts:
            u = part.strip().split(' ')[0]
            if u and not u.startswith(('http:', 'https:', 'mailto:', 'tel:', '#', 'data:')):
                yield u.split('#')[0]


TAG = re.compile(r'(<[^>]+>)')
KEEP = ('Au-ntourage',)


def keep_names(h):
    """Brand names with a hyphen inside stay on one line in visible text; the head, scripts, styles and attributes are left as they are."""
    cut = h.find('</head>')
    out, skip = [], False
    for part in TAG.split(h[cut:]):
        if part.startswith('<'):
            low = part[:7].lower()
            skip = True if low.startswith(('<script', '<style')) else False if low.startswith(('</scrip', '</styl')) else skip
            out.append(part)
        elif not skip:
            for n in KEEP:
                part = part.replace(n, f'<span class="nw">{n}</span>')
            out.append(part)
        else:
            out.append(part)
    return h[:cut] + ''.join(out)


def main():
    pages = {'index.html': b_home.build_home(b_misc.NOTES), 'portfolio.html': b_work.build_work()}
    # search summary for the preview host (ignored by browsers and search engines)
    pages['index.html'] = pages['index.html'].replace('</title>', '</title>\n<meta name="claude:search" content="A personal portfolio website for a marketer and UX designer. Scroll scenes: a window that flies over a harbour, a fanned deck of skill cards, a ferry that stops at five steps, plus a work archive, case studies and service pages. Like an agency site or an illustrated scrolling portfolio.">', 1)
    pages.update(b_work.build_cases())
    pages.update(b_svc.build_services())
    pages.update(b_misc.build_misc())

    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    css = '\n'.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob('css/*.css')))
    css = css.replace('url(media/', 'url(../media/')
    js = '\n'.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob('js/*.js')))
    with open(os.path.join(ROOT, 'assets', 'site.css'), 'w', encoding='utf-8') as f:
        f.write(css)
    with open(os.path.join(ROOT, 'assets', 'site.js'), 'w', encoding='utf-8') as f:
        f.write(js)
    pages = {name: keep_names(h) for name, h in pages.items()}
    for name, h in pages.items():
        with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
            f.write(h)

    missing = []
    for name, h in pages.items():
        for u in refs(h):
            if u and not os.path.exists(os.path.join(ROOT, u)):
                missing.append((name, u))
        for m in re.finditer(r'data-base="([^"]+)" ', h):  # about frames
            if not os.path.exists(os.path.join(ROOT, m.group(1), 'f001.webp')):
                missing.append((name, m.group(1)))
        for m in re.finditer(r'<script type="application/json"[^>]*>(.*?)</script>', h, re.S):
            json.loads(m.group(1))  # must parse
    for u in re.findall(r'url\(\.\./([^)]+)\)', css):
        if not os.path.exists(os.path.join(ROOT, u)):
            missing.append(('site.css', u))
    names = set(pages)
    for name, h in pages.items():
        for u in re.findall(r'href="([a-z0-9-]+\.html)', h):
            if u not in names:
                missing.append((name, u))
    # house rule: no em or en dashes anywhere a visitor can read them
    dashes = []
    for name, h in pages.items():
        for m in re.finditer('[\u2014\u2013]', h):
            dashes.append((name, h[max(0, m.start() - 40):m.end() + 40].replace('\n', ' ')))
    for m in re.finditer('[\u2014\u2013]', js):
        dashes.append(('site.js', js[max(0, m.start() - 40):m.end() + 40].replace('\n', ' ')))
    print(f'{len(pages)} pages, css {len(css)//1024} KB, js {len(js)//1024} KB')
    for m in sorted(set(missing)):
        print('MISSING', *m)
    for name, ctx in dashes:
        print('DASH', name, '...' + ctx + '...')
    return 1 if missing or dashes else 0


if __name__ == '__main__':
    sys.exit(main())
