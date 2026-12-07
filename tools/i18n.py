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
    if loadfaq(name): build_faq(L, loadfaq(name))
    build_pages(L)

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
    s = re.sub(r'href="/en/((?:examples|reviews|samples|articles)/[^"]*)"(?! hreflang)', r'href="/%s/\1"' % path, s)
    F = loadfaq(path)
    if F:  # this language's FAQ page: footer and pricing-note links and their labels
        s = re.sub(r'href="/en/faq/"(?! hreflang)', 'href="/%s/faq/"' % path, s)
        s = s.replace('>Scope, pricing and FAQ</span></a>', '>%s</span></a>' % F['link'])
        s = s.replace('>See full scope and FAQ</span>', '>%s</span>' % F['see'])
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

def loadfaq(path):
    """tools/i18n/faq/<path>.py holds this language's FAQ text as a dict F (see build_faq), or None."""
    f = os.path.join(HERE, 'i18n', 'faq', path + '.py')
    if not os.path.exists(f): return None
    ns = {}; exec(open(f, encoding='utf-8').read(), ns); return ns['F']

def faq_html(L, F):
    sp = lambda x: '<span lang="en">%s</span>' % x
    prices = ['$0', '$199', '$499', '$999']
    rows = '\n'.join('        <tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (sp(r[0]), prices[i], sp(r[1]), sp(r[2]), r[3] if r[3] == '–' else sp(r[3])) for i, r in enumerate(F['rows']))
    assert len(F['rows']) == 4 and len(F['th']) == 5
    li = lambda xs: ''.join('<li>%s</li>' % sp(x) for x in xs)
    return """<section class="band">
  <div class="wrap faq">
    <h1 class="ex-h">{h1}</h1>
    <p class="lead">{lead}</p>

    <h2>{pk_h}</h2>
    <p>{pk_p}</p>
    <div class="tbl"><table>
      <thead><tr>{th}</tr></thead>
      <tbody>
{rows}
      </tbody>
    </table></div>
    <p class="note">{pk_note}</p>
    <p><a class="btn ghost" href="/{path}/samples/">{see_s}</a> <a class="btn ghost" href="/{path}/#pricing">{incl}</a></p>

    <h2>{acc_h}</h2>
    <div class="fit">
      <div><h3>{acc_now}</h3>
        <ul>{acc}</ul></div>
      <div><h3>{no_h}</h3>
        <ul>{no}</ul></div>
    </div>

    <h2>{need_h}</h2>
    <ul>
{need}
    </ul>

    <h2>{proc_h}</h2>
    <ol>
{proc}
    </ol>
    <p>{never}</p>

    <h2>{faq_h}</h2>
{qa}

    <p><a class="btn main" href="/{path}/#contact">{cta}</a></p>
  </div>
</section>""".format(
        path=L.PATH, rows=rows, see_s=sp(L.T.get('See a sample of each package', 'See a sample of each package')), incl=sp(L.T.get('What each package includes', 'What each package includes')), th=''.join('<th>%s</th>' % sp(x) for x in F['th']),
        acc=li(F['acc']), no=li(F['no']),
        need='\n'.join('      <li>%s</li>' % sp(x) for x in F['need']),
        proc='\n'.join('      <li><b>%s</b> %s</li>' % (sp(b), sp(t)) for b, t in F['proc']),
        qa='\n'.join('    <div class="qa"><h3>%s</h3>\n      <p>%s</p></div>' % (sp(q), sp(a)) for q, a in F['qa']),
        **{k: sp(F[k]) for k in ('h1', 'lead', 'pk_h', 'pk_p', 'pk_note', 'acc_h', 'acc_now', 'no_h', 'need_h', 'proc_h', 'never', 'faq_h', 'cta')})

def build_faq(L, F):
    """Scope, pricing and FAQ page: the English FAQ page's header and footer, with this language's body, title and FAQPage data."""
    s = open(os.path.join(out, 'en', 'faq', 'index.html'), encoding='utf-8').read()
    s = re.sub(r'(<main id="top">).*?(</main>)', lambda m: m.group(1) + '\n' + faq_html(L, F) + '\n' + m.group(2), s, flags=re.S)
    s, n = re.subn(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>\n', '', s, flags=re.S); assert n == 1
    s = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s</title>' % F['title'], s, count=1)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + esc_attr(F['desc']) + '"', s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + esc_attr(F['title']) + '"', s, count=1)
    for k in sorted(L.T, key=len, reverse=True):  # header and footer labels
        for a, b, e in (('>', '<', lambda x: x), ('"', '"', esc_attr)):
            s = s.replace(a + k + b, a + e(L.T[k]) + b)
    qa = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in F['qa']]
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': qa}, ensure_ascii=False) + '</script>\n</head>', 1)
    finish(L, s, 'faq/')

# Examples, Reviews, Samples and Articles: each English page's text segments, swapped for this language's translations.
# Translations: tools/i18n/pages/<path>.json, {English segment: translation}. A segment is the inner HTML of a
# <span lang="en">/<b lang="en"> (Examples, Reviews) or of an h1/h2/p/li (Articles), plus "ALT|<alt text>",
# "Q|<quoted review>" (translation goes under the quote), the <title> and the meta description.
# A translation of a lone link may be the link text only; the link is kept around it.
import glob as _glob, html as _html
def page_subs():
    return ['examples/', 'reviews/', 'samples/', 'articles/'] + ['articles/%s/' % os.path.basename(os.path.dirname(f)) for f in sorted(_glob.glob(os.path.join(out, 'en', 'articles', '*', 'index.html')))]

def segments(s, sub):
    m = re.search(r'<main id="top">(.*?)</main>', s, re.S).group(1)
    L = [re.search(r'<title>(.*?)</title>', s).group(1), _html.unescape(re.search(r'<meta name="description" content="(.*?)"', s).group(1))]
    if sub.startswith('articles/'):
        found = [x[1].strip() for x in re.findall(r'<(h1|h2|p|li)(?: class="[^"]*")?(?: style="[^"]*")?>(.*?)</\1>', m, re.S)]
    else:
        found = [x[1] for x in re.findall(r'<(span|b) lang="en">(.*?)</\1>', m, re.S)] + ['Q|' + q for q in re.findall(r'<blockquote>(.*?)<small>', m, re.S)]
    found += ['ALT|' + _html.unescape(a) for a in re.findall(r'alt="([^"]+)"', m)]
    for x in found:
        if x and x not in L: L.append(x)
    return L

def tr_seg(en, t):
    a = re.fullmatch(r'(<a [^>]*>)(.*?)(</a>)(.*)', en, re.S)
    if a and '<a ' not in t: return a.group(1) + t + a.group(3) + a.group(4)
    return t

def build_pages(L):
    f = os.path.join(HERE, 'i18n', 'pages', L.PATH + '.json')
    D = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    for sub in page_subs():
        s = open(os.path.join(out, 'en', sub, 'index.html'), encoding='utf-8').read()
        segs = segments(s, sub)
        if D is not None:
            missing = [x for x in segs if x not in D]
            assert not missing, (L.PATH, sub, missing[:3])
            title, desc = D[segs[0]], D[segs[1]]
            s = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s</title>' % title, s, count=1)
            s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + esc_attr(desc) + '"', s)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + esc_attr(title) + '"', s, count=1)
            h0 = s.index('<main id="top">'); h1 = s.index('</main>')
            body = s[h0:h1]
            for x in sorted(segs[1:], key=len, reverse=True):
                t = D[x]
                if x.startswith('ALT|'):
                    body = body.replace('alt="%s"' % esc_attr(_html.escape(x[4:], quote=False)), 'alt="%s"' % esc_attr(t))
                elif x.startswith('Q|'):
                    body = body.replace('<blockquote>%s<small></small>' % x[2:], '<blockquote>%s<small><span lang="en">%s</span></small>' % (x[2:], t))
                else:
                    body = body.replace('>' + x + '<', '>' + tr_seg(x, t) + '<')
            s = s[:h0] + body + s[h1:]
        for k in sorted(L.T, key=len, reverse=True):  # header and footer labels
            for a, b, e in (('>', '<', lambda x: x), ('"', '"', esc_attr)):
                s = s.replace(a + k + b, a + e(L.T[k]) + b)
        finish(L, s, sub)

for n in (sys.argv[2:] or LANGS): build(n)
