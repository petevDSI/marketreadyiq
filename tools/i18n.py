# Builds the extra market homepages (vi, zh-tw, es-mx, en-in, tr, th) from the built English homepage.
# Usage, from the repo root, after tools/build.py:  python3 tools/i18n.py .
# Each language lives in tools/i18n/<path>.py with CODE, PATH, LANGNAME, TITLE and a dict T of {English: translation}.
# Every English string listed in KEYS must have a translation (en-in may keep English by omitting a key).
# Only the homepage is translated; menu links to Examples, Reviews, Articles and About open the English pages.
import re, sys, os, json, importlib.util
out = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
EN = open(os.path.join(out, 'en', 'index.html'), encoding='utf-8').read()
LANGS = ['vi', 'zh-tw', 'es-mx', 'en-in', 'tr', 'th']

def load(name):
    spec = importlib.util.spec_from_file_location('l_' + name.replace('-', '_'), os.path.join(HERE, 'i18n', name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

# English strings that must be translated: visible text, alt text, labels, meta, and strings inside the page script.
KEYS = [l.rstrip('\n') for l in open(os.path.join(HERE, 'i18n', 'keys.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]

def esc_js(t): return t.replace('\\', '\\\\').replace("'", "\\'")
def esc_attr(t): return t.replace('"', '&quot;')

def build(name):
    L = load(name); s = EN; T = L.T
    missing = [k for k in KEYS if k not in T and not getattr(L, 'KEEP_ENGLISH', False)]
    assert not missing, (name, missing)
    unknown = [k for k in T if k not in KEYS]
    assert not unknown, (name, unknown)
    # English labels drawn on the US-ready kit in the hero picture stay in English.
    PROTECT = ['>Sales sheet</text>']
    for i, x in enumerate(PROTECT): s = s.replace(x, '\x00%d\x00' % i)
    js0 = s.index('<script>')
    head, js = s[:js0], s[js0:]
    for k in sorted(T, key=len, reverse=True):
        v = T[k]; n = 0
        for a, b, e in (('>', '<', lambda x: x), ('"', '"', esc_attr)):
            pat = a + k + b
            n += head.count(pat); head = head.replace(pat, a + e(v) + b)
        for pat, rep in (("'" + k + "'", "'" + esc_js(v) + "'"), ('>' + k + '<', '>' + esc_js(v) + '<')):
            n += js.count(pat); js = js.replace(pat, rep)
        assert n, (name, 'not found', k)
    s = head + js
    for i, x in enumerate(PROTECT): s = s.replace('\x00%d\x00' % i, x)
    if hasattr(L, 'HOME_PHOTO'):  # this market's own photo beside "Returns are a real cost"
        src, alt, cap = L.HOME_PHOTO
        s, n = re.subn(r'<figure class="photo"><img src="/img/assembly-test\.jpg".*?</figure>',
            lambda m: '<figure class="photo"><img src="%s" alt="%s" loading="lazy" width="1200" height="675"><figcaption><span lang="en">%s</span></figcaption></figure>' % (src, esc_attr(alt), cap), s, flags=re.S)
        assert n == 1, L.PATH
    if hasattr(L, 'LOCAL'):  # this market's currency beside USD prices and in the calculator switch
        s, n = re.subn(r'const LOC=/\*LOC\*/[^\n]*', lambda m: 'const LOC=%s;' % json.dumps(L.LOCAL, ensure_ascii=False), s)
        assert n == 1, L.PATH
    finish(L, s, '')
    if hasattr(L, 'ABOUT'): build_about(L)

def finish(L, s, sub):
    """Language, links, menu, fonts and file output shared by the homepage and the About page."""
    code, path = L.CODE, L.PATH
    s = s.replace('<html lang="en-US" data-lang="en">', '<html lang="%s" data-lang="en">' % code, 1)
    s = re.sub(r'(?<!href)lang="en"', 'lang="%s"' % code, s)
    s = s.replace('<input type="hidden" name="lang" value="en">', '<input type="hidden" name="lang" value="%s">' % path)
    s = s.replace('<link rel="canonical" href="https://marketreadyiq.com/en/%s">' % sub, '<link rel="canonical" href="https://marketreadyiq.com/%s/%s">' % (path, sub))
    s = s.replace('<meta property="og:url" content="https://marketreadyiq.com/en/%s">' % sub, '<meta property="og:url" content="https://marketreadyiq.com/%s/%s">' % (path, sub))
    s = s.replace('class="logo" href="/en/"', 'class="logo" href="/%s/"' % path).replace('href="/en/#', 'href="/%s/#' % path)
    if hasattr(L, 'ABOUT'): s = re.sub(r'href="/en/about/"(?! hreflang)', 'href="/%s/about/"' % path, s)  # menu and footer, not the language menu
    s = re.sub(r'href="/en/(terms|privacy|cookies)/"(?! hreflang)', lambda m: 'href="/%s/%s/"' % (path, m.group(1)), s)  # footer and form links
    # Language menu: mark this language as current.
    s = s.replace('lang="en-US" aria-current="page">', 'lang="en-US" >')
    s, n = re.subn(r'(<a href="/%s/%s" hreflang="[^"]+" lang="[^"]+")\s*>' % (path, sub), r'\1 aria-current="page">', s); assert n == 1, (path, sub)
    s = s.replace('</svg>English</summary>', '</svg>%s</summary>' % L.LANGNAME, 1)
    if getattr(L, 'FONTS', ''):
        s = s.replace('"Helvetica Neue",Arial,', '"Helvetica Neue",Arial,%s,' % L.FONTS, 1)
    if getattr(L, 'CSS', ''):
        s = s.replace('</style>', L.CSS + '\n</style>', 1)
    for k, v in getattr(L, 'RAW', {}).items():  # exact replacements for anything outside the text contexts
        if sub == '': assert k in s, (path, k)
        s = s.replace(k, v)
    d = os.path.join(out, path, sub); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print('built', path + '/' + sub)

ABOUT_TPL = """<section class="band">
  <div class="wrap about">
    <div>
      <h1><span lang="en">{h1}</span></h1>
      <p class="name"><span lang="en">{name}</span></p>
{intro}
      <h2><span lang="en">{goals_h}</span></h2>
      <ul>
{goals}
      </ul>
      <h2><span lang="en">{name_h}</span></h2>
{name_ps}
      <p><a class="btn main" href="/{path}/#contact"><span lang="en">{cta}</span></a></p>
    </div>
    <div class="gallery" style="grid-template-columns:minmax(0,1fr);margin-top:0">
      <figure class="photo"><img src="{src0}" alt="{alt0}" width="1200" height="675"><figcaption><span lang="en">{cap0}</span></figcaption></figure>
      <figure class="photo"><img src="{src1}" alt="{alt1}" loading="lazy" width="1200" height="675"><figcaption><span lang="en">{cap1}</span></figcaption></figure>
      <figure class="photo"><img src="{src2}" alt="{alt2}" loading="lazy" width="1200" height="675"><figcaption><span lang="en">{cap2}</span></figcaption></figure>
    </div>
  </div>
</section>"""

def about_html(L):
    A = dict(L.ABOUT)
    para = lambda xs: '\n'.join('      <p><span lang="en">%s</span></p>' % x for x in xs)
    A['intro'] = para(A.pop('intro')); A['name_ps'] = para(A.pop('name_ps'))
    A['goals'] = '\n'.join('        <li><span lang="en">%s</span></li>' % x for x in A['goals'])
    srcs = ['/img/factory-walkthrough.jpg', '/img/remote-consultation.jpg', '/img/team-lunch.jpg']
    for i, ph in enumerate(A.pop('photos')):
        A['alt%d' % i] = esc_attr(ph[0]); A['cap%d' % i] = ph[1]; A['src%d' % i] = ph[2] if len(ph) > 2 else srcs[i]
    return ABOUT_TPL.format(path=L.PATH, **A)

def build_about(L):
    """About page: the English About page's header and footer, with this language's own ABOUT body and title."""
    s = open(os.path.join(out, 'en', 'about', 'index.html'), encoding='utf-8').read()
    s = re.sub(r'(<main id="top">).*?(</main>)', lambda m: m.group(1) + '\n' + about_html(L) + '\n' + m.group(2), s, flags=re.S)
    s = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s</title>' % L.ABOUT_TITLE, s, count=1)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + esc_attr(L.ABOUT_DESC) + '"', s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + esc_attr(L.ABOUT_TITLE) + '"', s, count=1)
    for k in sorted(L.T, key=len, reverse=True):  # header and footer labels
        for a, b, e in (('>', '<', lambda x: x), ('"', '"', esc_attr)):
            s = s.replace(a + k + b, a + e(L.T[k]) + b)
    finish(L, s, 'about/')

for n in (sys.argv[2:] or LANGS): build(n)
