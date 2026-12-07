# Builds the Articles section from tools/articles/*.md (one file per article,
# with a "## 中文版" section and a "## English version" section).
# Called by build.py; returns page bodies for /{lang}/articles/ and each article.
import re,os,glob,html

def _inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    def url(m):
        u=m.group(0); h=re.sub(r'^https://marketreadyiq\.com','',u)
        return f'<a href="{h}">{u}</a>'
    return re.sub(r'https?://[^\s<）)]+',url,t)

def _link(label,u):
    h=re.sub(r'^https://marketreadyiq\.com','',u)
    ext='' if h.startswith('/') else ' rel="noopener"'
    return f'<a href="{html.escape(h)}"{ext}>{_inline(label)}</a>'

def _body(lines):
    out=[];i=0
    while i<len(lines):
        l=lines[i].rstrip()
        if not l: i+=1; continue
        if l.startswith('### '): out.append(f'<h2>{_inline(l[4:])}</h2>'); i+=1; continue
        if l.startswith('>'):
            q=[]
            while i<len(lines) and lines[i].startswith('>'): q.append(lines[i][1:].strip()); i+=1
            out.append('<blockquote>'+''.join(f'<p>{_inline(x)}</p>' for x in q if x)+'</blockquote>'); continue
        m=re.match(r'^(- |\d+\. )',l)
        if m:
            tag='ul' if l.startswith('- ') else 'ol'; items=[]
            while i<len(lines) and re.match(r'^(- |\d+\. )',lines[i]):
                x=re.sub(r'^(- |\d+\. )','',lines[i].rstrip())
                s=re.match(r'^(.+?)[：:]\s*(https?://\S+)$',x)
                items.append(_link(s.group(1),s.group(2)) if s else _inline(x)); i+=1
            out.append(f'<{tag}>'+''.join(f'<li>{x}</li>' for x in items)+f'</{tag}>'); continue
        m=re.match(r'^👉\s*(.+?)[：:]\s*(https?://\S+)$',l)
        if m: out.append(f'<p class="cta">{_link(m.group(1),m.group(2))} →</p>'); i+=1; continue
        if re.fullmatch(r'\*[^*].*[^*]\*',l): out.append(f'<p class="note">{_inline(l[1:-1])}</p>'); i+=1; continue
        out.append(f'<p>{_inline(l)}</p>'); i+=1
    return '\n'.join(out)

def load(tdir):
    arts=[]
    for f in sorted(glob.glob(os.path.join(tdir,'articles','*.md'))):
        slug=re.sub(r'^\d+-','',os.path.basename(f)[:-3]); src=open(f).read()
        zh=src.split('## 中文版',1)[1].split('\n',1)[1].split('\n---\n',1)[0]
        en=src.split('## English version',1)[1].split('\n',1)[1]
        a={'slug':slug}
        for lang,txt,tk,ik in (('zh',zh,'**标题：**','**导语：**'),('en',en,'**Title:**','**Intro:**')):
            ls=txt.strip().split('\n'); title=intro=''; rest=[]
            for l in ls:
                if l.startswith(tk): title=l[len(tk):].strip()
                elif l.startswith(ik): intro=l[len(ik):].strip()
                else: rest.append(l)
            a[lang]=dict(title=title,intro=intro,html=_body(rest))
        arts.append(a)
    return arts

T={'zh':dict(h='文章',lead='写给中国制造商和亚马逊卖家的实用文章：说明书、包装、listing 与退货。每个数据都附有来源。',
             back='← 全部文章',read='阅读全文',
             review='中文版本为 AI 辅助翻译，母语审校中。如有表达不当，欢迎指正。'),
   'en':dict(h='Articles',lead='Practical guides for Chinese manufacturers and Amazon sellers: instructions, packaging, listings and returns. Every figure links to its source.',
             back='← All articles',read='Read the article',review='')}

def index_body(lang,arts):
    t=T[lang]; cards=''.join(
        f'<article class="art-card"><h2><a href="/{{{{PATH}}}}/articles/{a["slug"]}/">{_inline(a[lang]["title"])}</a></h2>'
        f'<p>{_inline(a[lang]["intro"])}</p><p><a href="/{{{{PATH}}}}/articles/{a["slug"]}/">{t["read"]} →</a></p></article>' for a in arts)
    note=f'<p class="note">{t["review"]}</p>' if t['review'] else ''
    return f'<section class="band"><div class="wrap"><h1 class="ex-h">{t["h"]}</h1><p class="lead">{t["lead"]}</p>{note}<div class="art-list">{cards}</div></div></section>\n'

def article_body(lang,a):
    t=T[lang]; x=a[lang]
    note=f'<p class="note">{t["review"]}</p>' if t['review'] else ''
    return (f'<section class="band"><div class="wrap prose"><p><a href="/{{{{PATH}}}}/articles/">{t["back"]}</a></p>'
            f'<h1 class="ex-h">{_inline(x["title"])}</h1>{note}<p class="lead">{_inline(x["intro"])}</p>\n{x["html"]}\n'
            f'<p style="margin-top:40px"><a href="/{{{{PATH}}}}/articles/">{t["back"]}</a></p></div></section>\n')
