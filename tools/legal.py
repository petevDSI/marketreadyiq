# Builds the Terms of Service, Privacy Policy and Cookie Notice pages for every language.
# Usage, from the repo root, after tools/build.py and tools/i18n.py:  python3 tools/legal.py .   (tools/build.py runs it)
# Text: tools/legal/<path>.py (English master: tools/legal/en.py). Business details: tools/legal/site.py.
# Each page reuses its language's built About page for the header, footer, language menu and styles.
import os, re, sys, html, importlib.util
out = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
PATHS = ['en', 'zh-cn', 'vi', 'zh-tw', 'es-mx', 'en-in', 'tr', 'th']
DOCS = ['terms', 'privacy', 'cookies']

def load(name):
    spec = importlib.util.spec_from_file_location('legal_' + name.replace('-', '_'), os.path.join(HERE, 'legal', name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

SITE = load('site')
CSS = """.legal{max-width:52em}
.legal h1{font-size:clamp(30px,4vw,44px);line-height:1.15;margin:0 0 8px}
.legal .upd{color:var(--mute);font-size:14px;margin:0 0 20px}
.legal h2{font-size:22px;margin:36px 0 8px;scroll-margin-top:84px}
.legal p,.legal li{line-height:1.75}
.legal ul{padding-left:22px}
.legal a{color:var(--teal)}
.legal .toc{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:14px 20px;margin:20px 0 8px;font-size:15px}
.legal .toc b{display:block;margin-bottom:4px}
.legal .toc ol{margin:0;padding-left:22px;columns:2 18em}
.legal .more{border-top:1px solid var(--line);margin-top:40px;padding-top:16px}"""

def fill(s, path):
    for k in ('ENTITY', 'ADDRESS', 'EMAIL', 'STATE'):
        s = s.replace('{%s}' % k, getattr(SITE, k))
    return s.replace('{P}', path)

def blocks(items):
    r = []
    for b in items:
        if isinstance(b, list): r.append('<ul>\n' + '\n'.join('<li>%s</li>' % x for x in b) + '\n</ul>')
        else: r.append('<p>%s</p>' % b)
    return '\n'.join(r)

def body(L, name, path):
    D = getattr(L, name.upper())
    secs = []
    for h, items in D['sections']:
        if h == '__REGIONS__':
            secs.append((L.REGIONS_H, ''))
            for code in L.MY_REGIONS:
                rh, ritems = L.REGIONS[code]
                secs.append((rh, blocks(ritems), 'sub'))
            continue
        secs.append((h, blocks(items)))
    toc = []; parts = []
    for i, s in enumerate(secs, 1):
        sid = 's%d' % i
        if len(s) == 3:  # a country inside "Information for specific countries"
            parts.append('<h3 id="%s" style="font-size:18px;margin:24px 0 6px;scroll-margin-top:84px">%s</h3>\n%s' % (sid, s[0], s[1]))
            continue
        toc.append('<li><a href="#%s">%s</a></li>' % (sid, s[0]))
        parts.append('<h2 id="%s">%s</h2>\n%s' % (sid, s[0], s[1]))
    others = ' · '.join('<a href="/%s/%s/">%s</a>' % (path, d, getattr(L, d.upper())['h1']) for d in DOCS if d != name)
    h = """<section class="band">
  <div class="wrap legal">
<h1>%s</h1>
<p class="upd">%s</p>
<p>%s</p>
<nav class="toc" aria-label="%s"><b>%s</b><ol>
%s
</ol></nav>
%s
<p class="more">%s: %s</p>
  </div>
</section>""" % (D['h1'], L.UPDATED, D['intro'], html.escape(L.ON_PAGE), L.ON_PAGE, '\n'.join(toc), '\n'.join(parts), L.OTHER, others)
    return fill(h, path)

def build(path):
    L = load(path)
    shell = open(os.path.join(out, path, 'about', 'index.html'), encoding='utf-8').read()
    for name in DOCS:
        D = getattr(L, name.upper())
        s = re.sub(r'(<main id="top">).*?(</main>)', lambda m: m.group(1) + '\n' + body(L, name, path) + '\n' + m.group(2), shell, flags=re.S)
        s = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s</title>' % html.escape(D['title']), s, count=1)
        s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + html.escape(D['desc']) + '"', s)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + html.escape(D['title']) + '"', s, count=1)
        # Canonical, og:url, hreflang links and the language menu point to this page instead of About.
        s = re.sub(r'(href|content)="https://marketreadyiq\.com/([a-z-]+)/about/"', r'\1="https://marketreadyiq.com/\2/%s/"' % name, s)
        s = re.sub(r'href="/([a-z-]+)/about/" hreflang=', r'href="/\1/%s/" hreflang=' % name, s)
        s = s.replace('</style>', CSS + '\n</style>', 1)
        assert '{' + 'P}' not in s and '__REGIONS__' not in s, (path, name)
        d = os.path.join(out, path, name); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print('legal: built', path)

for p in (sys.argv[2:] or PATHS): build(p)
todo = [k for k in ('ENTITY', 'ADDRESS', 'EMAIL', 'STATE') if '[' in getattr(SITE, k)]
if todo: print('legal: WARNING placeholders still to fill in tools/legal/site.py:', ', '.join(todo))
