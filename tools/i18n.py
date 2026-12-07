# Builds the extra market homepages (vi, zh-tw, es-mx, en-in, tr, th) from the built English homepage.
# Usage, from the repo root, after tools/build.py:  python3 tools/i18n.py .
# Each language lives in tools/i18n/<path>.py with CODE, PATH, LANGNAME, TITLE and a dict T of {English: translation}.
# Every English string listed in KEYS must have a translation (en-in may keep English by omitting a key).
# Only the homepage is translated; menu links to Examples, Reviews, Articles and About open the English pages.
import re, sys, os, importlib.util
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
    code, path = L.CODE, L.PATH
    s = s.replace('<html lang="en-US" data-lang="en">', '<html lang="%s" data-lang="en">' % code, 1)
    s = re.sub(r'(?<!href)lang="en"', 'lang="%s"' % code, s)
    s = s.replace('<input type="hidden" name="lang" value="en">', '<input type="hidden" name="lang" value="%s">' % path)
    s = s.replace('<link rel="canonical" href="https://marketreadyiq.com/en/">', '<link rel="canonical" href="https://marketreadyiq.com/%s/">' % path)
    s = s.replace('<meta property="og:url" content="https://marketreadyiq.com/en/">', '<meta property="og:url" content="https://marketreadyiq.com/%s/">' % path)
    s = s.replace('class="logo" href="/en/"', 'class="logo" href="/%s/"' % path).replace('href="/en/#', 'href="/%s/#' % path)
    # Language menu: mark this language as current.
    s = s.replace('hreflang="en-US" lang="en-US" aria-current="page">', 'hreflang="en-US" lang="en-US" >')
    s, n = re.subn(r'(<a href="/%s/" hreflang="[^"]+" lang="[^"]+")>' % path, r'\1 aria-current="page">', s); assert n == 1, name
    s = s.replace('</svg>English</summary>', '</svg>%s</summary>' % L.LANGNAME, 1)
    if getattr(L, 'FONTS', ''):
        s = s.replace('"Helvetica Neue",Arial,', '"Helvetica Neue",Arial,%s,' % L.FONTS, 1)
    if getattr(L, 'CSS', ''):
        s = s.replace('</style>', L.CSS + '\n</style>', 1)
    for k, v in getattr(L, 'RAW', {}).items():  # exact replacements for anything outside the text contexts
        assert k in s, (name, k); s = s.replace(k, v)
    d = os.path.join(out, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print('built', path)

for n in (sys.argv[2:] or LANGS): build(n)
