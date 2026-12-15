# Search-engine files, built after tools/build.py and tools/i18n.py.
# Usage, from the repo root:  python3 tools/seo.py .   (tools/build.py runs it for you)
#
# 1. index.html at the root: a language chooser. It never redirects a first-time visitor or a crawler.
#    Google advises against redirecting by browser language, because crawlers would then see only one version.
#    It marks the visitor's browser language as "suggested", and only forwards visitors who picked a language
#    here before (remembered in their own browser). It is the x-default page for the homepages.
# 2. sitemap.xml: every page, with its language versions, read from each page's own hreflang links.
# 3. A check that stops the build if any hreflang link is missing, one-way, or points to a page that does not exist,
#    or if a page's canonical link is not its own address.
import os, re, sys, html, importlib.util
out = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://marketreadyiq.com'

# path, hreflang, name in its own language, tagline (None: taken from tools/i18n/<path>.py)
EN_TAG = 'Clear English instructions and product materials for manufacturers selling to the United States.'
LANGS = [
    ('en', 'en', 'English', EN_TAG),
    ('zh-cn', 'zh-CN', '简体中文', '为销往美国的制造商提供清晰的英文说明书和产品资料。'),
    ('vi', 'vi', 'Tiếng Việt', None),
    ('zh-tw', 'zh-TW', '繁體中文（台灣）', None),
    ('es-mx', 'es-MX', 'Español (México)', None),
    ('en-in', 'en-IN', 'English (India)', None),
    ('tr', 'tr', 'Türkçe', None),
    ('th', 'th', 'ไทย', None),
]

def tagline(path):
    spec = importlib.util.spec_from_file_location('l', os.path.join(HERE, 'i18n', path + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.T.get(EN_TAG, EN_TAG)

ROOT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="verification" content="798d818bda80935c9c762a7acb9dc062" />
<title>MarketReadyIQ | Choose your language</title>
<meta name="description" content="MarketReadyIQ: clear English instructions, packaging copy and product materials for manufacturers selling to the United States. Choose your language.">
<link rel="canonical" href="{site}/">
{alts}
<meta property="og:title" content="MarketReadyIQ">
<meta property="og:site_name" content="MarketReadyIQ">
<meta property="og:description" content="Clear English instructions and product materials for manufacturers selling to the United States.">
<meta property="og:url" content="{site}/">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","@id":"{site}/#website","name":"MarketReadyIQ","url":"{site}/","inLanguage":[{inlang}],"publisher":{{"@type":"Organization","@id":"{site}/#org","name":"MarketReadyIQ","url":"{site}/","logo":"{site}/favicon.svg","founder":{{"@type":"Person","name":"Pete Volk"}}}}}}</script>
<script>
// Returning visitors who chose a language here before go straight to it. Nobody else is redirected.
try{{var c=localStorage.getItem('mriq-lang');if(c&&/^\\/(en|zh-cn|vi|zh-tw|es-mx|en-in|tr|th)\\/$/.test(c))location.replace(c)}}catch(e){{}}
</script>
<style>
:root{{color-scheme:light dark}}
body{{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","PingFang TC","Microsoft YaHei","Microsoft JhengHei","Leelawadee UI",Tahoma,sans-serif;background:#10283E;color:#fff;min-height:100vh;display:grid;place-items:center}}
main{{max-width:960px;padding:40px 20px}}
.logo{{font-weight:800;font-size:22px;letter-spacing:.3px}} .logo b{{color:#C8A76A}}
h1{{font-size:clamp(24px,4vw,34px);line-height:1.25;margin:14px 0 6px}}
p.lead{{color:#c9d4de;margin:0 0 28px}}
ul{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}}
a.card{{display:block;height:100%;box-sizing:border-box;padding:16px 18px;border:1px solid #2d4a64;border-radius:10px;color:#fff;text-decoration:none;background:#132f49}}
a.card:hover,a.card:focus-visible{{border-color:#C8A76A}}
a.card strong{{display:block;font-size:18px}} a.card span{{display:block;color:#c9d4de;font-size:14px;margin-top:4px}}
a.card.sug{{border-color:#C8A76A;box-shadow:0 0 0 1px #C8A76A}}
a.card em{{display:none;font-style:normal;font-size:12px;color:#10283E;background:#C8A76A;border-radius:99px;padding:1px 8px;margin-top:8px;width:max-content}}
a.card.sug em{{display:block}}
</style>
</head>
<body>
<main>
<div class="logo">MarketReadyIQ<b>.</b></div>
<h1>{tag}</h1>
<p class="lead">Choose your language. You can switch at any time from the globe menu at the top of every page.</p>
<ul>
{cards}
</ul>
</main>
<script>
// Highlight the version that matches the browser language (no redirect), and remember the visitor's choice.
(function(){{try{{var l=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase(),p='/en/';
if(/^zh-(tw|hk|mo|hant)/.test(l))p='/zh-tw/';else if(/^zh/.test(l))p='/zh-cn/';else if(/^vi/.test(l))p='/vi/';else if(/^es/.test(l))p='/es-mx/';
else if(/^tr/.test(l))p='/tr/';else if(/^th/.test(l))p='/th/';else if(/^(hi|en-in)/.test(l))p='/en-in/';
var a=document.querySelector('a.card[href="'+p+'"]');if(a)a.classList.add('sug');}}catch(e){{}}
document.querySelectorAll('a.card').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('mriq-lang',a.getAttribute('href'))}}catch(e){{}}}})}});}})();
</script>
</body>
</html>
"""

def build_root():
    alts = '\n'.join('<link rel="alternate" hreflang="%s" href="%s/%s/">' % (h, SITE, p) for p, h, n, t in LANGS)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s/">' % SITE
    cards = []
    for p, h, n, t in LANGS:
        t = t or tagline(p)
        cards.append('<li><a class="card" href="/%s/" hreflang="%s" lang="%s"><strong>%s</strong><span>%s</span><em lang="en">Suggested for your browser</em></a></li>'
                     % (p, h, h, html.escape(n), html.escape(t)))
    inlang = ','.join('"%s"' % h for p, h, n, t in LANGS)
    s = ROOT.format(site=SITE, alts=alts, cards='\n'.join(cards), inlang=inlang, tag=html.escape(EN_TAG))
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)

def pages():
    """Every built page: its URL, canonical link and hreflang links."""
    found = {}
    for root, dirs, files in os.walk(out):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in ('tools', 'api', 'img', 'node_modules', 'supabase'))
        if 'index.html' in files:
            rel = os.path.relpath(root, out).replace(os.sep, '/')
            url = SITE + '/' + ('' if rel == '.' else rel + '/')
            s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
            head = s[:s.index('</head>')]
            can = re.search(r'<link rel="canonical" href="([^"]+)">', head)
            alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', head)
            found[url] = (can.group(1) if can else None, alts)
    return found

def check(found):
    errors = []
    for url, (can, alts) in found.items():
        if can != url: errors.append('%s: canonical is %s' % (url, can))
        codes = [h for h, u in alts]
        if len(codes) != len(set(codes)): errors.append('%s: duplicate hreflang code' % url)
        if url not in [u for h, u in alts if h != 'x-default'] and url != SITE + '/':
            errors.append('%s: does not list itself' % url)
        if alts and 'x-default' not in codes: errors.append('%s: no x-default' % url)
        for h, u in alts:
            if u not in found: errors.append('%s: %s points to missing page %s' % (url, h, u)); continue
            if sorted(found[u][1]) != sorted(alts): errors.append('%s and %s list different language versions' % (url, u))
    assert not errors, '\n'.join(errors)

def build_sitemap(found):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for url in sorted(found, key=lambda u: (u.count('/'), u)):
        lines.append('  <url><loc>%s</loc>' % url)
        for h, u in found[url][1]:
            lines.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (h, u))
        lines[-1] += '</url>' if found[url][1] else ''
        if not found[url][1]: lines[-1] += '</url>'
    lines.append('</urlset>')
    open(os.path.join(out, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

build_root()
found = pages()
check(found)
build_sitemap(found)
print('seo: %d pages in sitemap, hreflang links all reciprocal' % len(found))
