# Usage, from the repo root: python3 tools/build.py tools/src.html .
# Builds /zh-cn/ and /en/ home pages, the extra market homepages (tools/i18n.py), subpages (about, examples, reviews, faq, samples) and the Articles section.
import re,sys,os
src=open(sys.argv[1]).read();out=sys.argv[2]
T=os.path.dirname(sys.argv[1])
L={'zh':dict(PATH='zh-cn',HTMLLANG='zh-CN',TITLE='MarketReadyIQ｜英文说明书与美国市场产品资料',DESC='为中国制造商提供英文说明书、包装文案、销售资料和品牌命名服务，人工审核，助您进入美国市场。',SEAL='#C8102E',ATITLE='关于我们｜MarketReadyIQ',ADESC='MarketReadyIQ 创始人沃彼德（Pete Volk）：约二十五年美国制造设备销售经验。',ETITLE='说明书翻译修正案例｜MarketReadyIQ',EDESC='七份真实产品说明的翻译问题分析，以及符合美国市场的改写示例。',RTITLE='美国买家怎么评价说明书｜MarketReadyIQ',RDESC='美国亚马逊买家对说明书的真实评价，以及对应的改进方法。',FTITLE='服务范围、价格与常见问题｜MarketReadyIQ',STITLE='交付样本：每个套餐的完整示例｜MarketReadyIQ',SDESC='下载免费评估评分表、产品基础包、市场就绪包和自有品牌上市包的完整样本 PDF，以及改写前后对比示例。',FDESC='英文说明书改写的价格、交付周期、承接产品、所需资料和审核流程。产品基础包 199 美元，市场就绪包 499 美元。'),
   'en':dict(PATH='en',HTMLLANG='en-US',TITLE='MarketReadyIQ | Clear English instructions for manufacturers selling to the US',DESC='Clear English instructions, packaging copy, sales sheets and product materials for manufacturers and importers selling to the United States. Human-reviewed.',SEAL='#C8A76A',ATITLE='About | MarketReadyIQ',ADESC='MarketReadyIQ founder Pete Volk (沃彼德): about 25 years selling manufactured equipment to US buyers.',ETITLE='Instruction rewrites: before and after | MarketReadyIQ',EDESC='Seven real product instruction sheets, what went wrong in translation, and how we would rewrite them for US buyers.',RTITLE='What US buyers say about instructions | MarketReadyIQ',RDESC='Real Amazon review headlines about product instructions, and how to fix each problem.',FTITLE='Scope, pricing and FAQ | MarketReadyIQ',STITLE='Sample deliverables: what each package looks like | MarketReadyIQ',SDESC='Download full sample PDFs of the free audit scorecard and the Product Essentials, Market Ready and Private Label Launch packages, plus a before-and-after rewrite.',FDESC='What an English manual rewrite costs, turnaround, products accepted, what we need from you and how every page is checked. From $199 per product.')}
def page(lang,v,s,sub):
    other='en' if lang=='zh' else 'zh'
    for k,val in v.items(): s=s.replace('{{%s}}'%k,val)
    s=s.replace('{{SUB}}',sub).replace('{{LANG}}',lang).replace('{{CURZH}}','aria-current="page"' if lang=='zh' else '').replace('{{CUREN}}','aria-current="page"' if lang=='en' else '').replace('{{MSUB}}',sub).replace('{{LANGNAME}}','简体中文' if lang=='zh' else 'English')
    s=re.sub(r'<span lang="%s">[^<]*(?:<(?:br|img [^>]*)>[^<]*)*</span>'%other,'',s)
    s=re.sub(r'<b lang="%s">[^<]*</b>'%other,'',s)
    assert 'lang="%s"'%other not in s.replace('hreflang',''),lang
    assert '{{' not in s, re.findall(r'\{\{\w+\}\}',s)
    if lang=='en': s=re.sub(r'(<option value="\w+">)[^<]*? / ',r'\1',s)  # English options without the Chinese prefix
    d=f'{out}/{v["PATH"]}/{sub}'; os.makedirs(d,exist_ok=True)
    open(d+'index.html','w').write(s)
import html as _h
sys.path.insert(0,T); import articles as AR
ARTS=AR.load(T)
def subpage(lang,v,sub,body,title,desc):
    a=re.sub(r'(<main id="top">).*?(</main>)',lambda m:m.group(1)+'\n'+body+m.group(2),src,flags=re.S)
    a=re.sub(r'<script>.*?</script>\n?','',a,flags=re.S)
    a=a.replace('<title>{{TITLE}}</title>','<title>{{XT}}</title>').replace('content="{{DESC}}"','content="{{XD}}"').replace('content="{{TITLE}}"','content="{{XT}}"')
    a=a.replace('og:url" content="https://marketreadyiq.com/{{PATH}}/"','og:url" content="https://marketreadyiq.com/{{PATH}}/%s"'%sub)
    a=re.sub(r'(href="https://marketreadyiq\.com/(?:zh-cn|en|vi|zh-tw|es-mx|en-in|tr|th|\{\{PATH\}\})/)"',r'\1%s"'%sub,a)
    # x-default: the language chooser at / for homepages, the English page for everything else.
    a=a.replace('hreflang="x-default" href="https://marketreadyiq.com/"','hreflang="x-default" href="https://marketreadyiq.com/en/%s"'%sub)
    page(lang,dict(v,XT=title,XD=desc),a,sub)
def faq_jsonld(path):
    # FAQPage structured data from the built page's own questions and answers, so the two never differ.
    import json
    s=open(path).read()
    strip=lambda x:_h.unescape(re.sub(r'<[^>]+>','',x)).strip()
    qa=[{'@type':'Question','name':strip(q),'acceptedAnswer':{'@type':'Answer','text':strip(a)}} for q,a in re.findall(r'<div class="qa"><h3>(.*?)</h3>\s*<p>(.*?)</p></div>',s,flags=re.S)]
    assert len(qa)>=5,(path,len(qa))
    ld='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'FAQPage','mainEntity':qa},ensure_ascii=False)+'</script>\n'
    open(path,'w').write(s.replace('</head>',ld+'</head>',1))
for lang,v in L.items():
    page(lang,v,src,'')
    # Subpages: same header/footer, own content in <main>, no page script.
    for sub,fn,tk,dk in (('about/','about.html','ATITLE','ADESC'),('examples/','examples.html','ETITLE','EDESC'),('reviews/','reviews.html','RTITLE','RDESC'),('faq/','faq.html','FTITLE','FDESC'),('samples/','samples.html','STITLE','SDESC')):
        subpage(lang,v,sub,open(os.path.join(T,fn)).read(),v[tk],v[dk])
        if sub=='faq/': faq_jsonld(f'{out}/{v["PATH"]}/faq/index.html')
    # Articles section, built from tools/articles/*.md (see articles.py).
    sep='｜' if lang=='zh' else ' | '
    t=AR.T[lang]
    subpage(lang,v,'articles/',AR.index_body(lang,ARTS),t['h']+sep+'MarketReadyIQ',_h.escape(t['lead']))
    for x in ARTS:
        subpage(lang,v,'articles/%s/'%x['slug'],AR.article_body(lang,x),_h.escape(x[lang]['title']+sep+'MarketReadyIQ'),_h.escape(x[lang]['intro'][:150]))
# Extra market homepages (vi, zh-tw, es-mx, en-in, tr, th) from the English homepage. See tools/i18n.py.
import subprocess
subprocess.run([sys.executable, os.path.join(T,'i18n.py'), out], check=True)
# Terms, Privacy and Cookie pages for every language. See tools/legal.py.
subprocess.run([sys.executable, os.path.join(T,'legal.py'), out], check=True)
# Language chooser at /, sitemap.xml, and a check that every hreflang link is reciprocal. See tools/seo.py.
subprocess.run([sys.executable, os.path.join(T,'seo.py'), out], check=True)
