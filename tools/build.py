import re,sys,os
src=open(sys.argv[1]).read();out=sys.argv[2]
L={'zh':dict(PATH='zh-cn',HTMLLANG='zh-CN',TITLE='MarketReadyIQ｜英文说明书与美国市场产品资料',DESC='为中国制造商提供英文说明书、包装文案、销售资料和品牌命名服务，人工审核，助您进入美国市场。',SEAL='#C8102E'),
   'en':dict(PATH='en',HTMLLANG='en-US',TITLE='MarketReadyIQ | US-market product documentation',DESC='English manuals, packaging copy, sales sheets and brand naming for Chinese manufacturers selling in the US. Human-reviewed.',SEAL='#C8A76A')}
for lang,v in L.items():
    other='en' if lang=='zh' else 'zh'
    s=src
    for k,val in v.items(): s=s.replace('{{%s}}'%k,val)
    s=s.replace('{{LANG}}',lang).replace('{{CURZH}}','aria-current="page"' if lang=='zh' else '').replace('{{CUREN}}','aria-current="page"' if lang=='en' else '')
    s=re.sub(r'<span lang="%s">[^<]*(?:<br>[^<]*)*</span>'%other,'',s)
    s=re.sub(r'<b lang="%s">[^<]*</b>'%other,'',s)
    assert 'lang="%s"'%other not in s.replace('hreflang',''),lang
    assert '{{' not in s
    os.makedirs(f'{out}/{v["PATH"]}',exist_ok=True)
    open(f'{out}/{v["PATH"]}/index.html','w').write(s)
