import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert a in s, a[:60]
    s=s.replace(a,b)
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">\n',
'''<meta name="description" content="{{DESC}}">
<link rel="canonical" href="https://marketreadyiq.com/{{PATH}}/">
<link rel="alternate" hreflang="zh-CN" href="https://marketreadyiq.com/zh-cn/">
<link rel="alternate" hreflang="en-US" href="https://marketreadyiq.com/en/">
<link rel="alternate" hreflang="x-default" href="https://marketreadyiq.com/zh-cn/">
<meta property="og:title" content="MarketReadyIQ">
<meta property="og:description" content="{{DESC}}">
<meta property="og:url" content="https://marketreadyiq.com/{{PATH}}/">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
''')
rep('<title>MarketReadyIQ</title>','<title>{{TITLE}}</title>')
rep('<html lang="zh-CN" data-lang="zh">','<html lang="{{HTMLLANG}}" data-lang="{{LANG}}">')
rep('font:16px/1.6 Inter,"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif','font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC",sans-serif')
rep(':lang(zh) {font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",Inter,sans-serif}\n','')
rep('font-family="Noto Sans SC,sans-serif"','font-family="PingFang SC,Microsoft YaHei,sans-serif"')
s=s.replace('font-family="Noto Sans SC,sans-serif"','font-family="PingFang SC,Microsoft YaHei,sans-serif"').replace('font-family="Inter,sans-serif"','font-family="Helvetica,Arial,sans-serif"')
rep('   TYPE Inter for English, Noto Sans SC for Chinese (self-host both before launch)','   TYPE system fonts only (PingFang / Microsoft YaHei for Chinese): nothing loads from Google, which is blocked in mainland China\n   RED Chinese red #C8102E accent on the Chinese page: main buttons, recommended plan, review seal')
rep('--gold:#C8A76A;','--gold:#C8A76A;--red:#C8102E;')
rep('.btn.main:hover{background:#12697a}','''.btn.main:hover{background:#12697a}
html[data-lang=zh] .btn.main{background:var(--red)}
html[data-lang=zh] .btn.main:hover{background:#a50d25}
html[data-lang=zh] .plan.hot{border-color:var(--red)}
.tag{display:inline-block;align-self:flex-start;background:var(--teal);color:#fff;font-size:13px;font-weight:600;border-radius:999px;padding:2px 10px;margin-bottom:10px}
html[data-lang=zh] .tag{background:var(--red)}''')
# language switch as links
rep('''    <div class="lang" role="group" aria-label="Language">
      <button id="lzh" type="button" aria-pressed="true">简体中文</button>
      <button id="len" type="button" aria-pressed="false">EN</button>
    </div>''','''    <div class="lang" role="group" aria-label="Language">
      <a href="/zh-cn/" hreflang="zh-CN" {{CURZH}}>简体中文</a>
      <a href="/en/" hreflang="en-US" {{CUREN}}>EN</a>
    </div>''')
rep('.lang button{font:inherit;font-size:14px;border:0;background:none;color:var(--ink);padding:9px 12px;cursor:pointer;min-height:40px}\n.lang button[aria-pressed=true]{background:var(--navy);color:#fff}\n:root[data-theme=dark] .lang button[aria-pressed=true]{background:var(--teal)}\n@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .lang button[aria-pressed=true]{background:var(--teal)}}',
'.lang a{font-size:14px;color:var(--ink);padding:9px 12px;min-height:40px;display:flex;align-items:center;text-decoration:none}\n.lang a[aria-current]{background:var(--navy);color:#fff}\n:root[data-theme=dark] .lang a[aria-current]{background:var(--teal)}\n@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .lang a[aria-current]{background:var(--teal)}}')
# red review seal on zh
rep('<circle r="34" fill="#10283E" stroke="#C8A76A" stroke-width="3"/>','<circle r="34" fill="#10283E" stroke="{{SEAL}}" stroke-width="3"/>')
# recommended tag
rep("<div class=\"plan${p[3]?' hot':''}\">","<div class=\"plan${p[3]?' hot':''}\">${p[3]?'<span class=\"tag\"><span lang=\"zh\">推荐</span><span lang=\"en\">Recommended</span></span>':''}")
# remove setLang js
a=s.index("const root=document.documentElement,bz=");b=s.index("const f=document.getElementById('f')")
s=s[:a]+"const root=document.documentElement;\n"+s[b:]
# form endpoint
rep("const f=document.getElementById('f'),","// Paste your form service endpoint here (for example a Formspree form URL). Empty = demo mode.\nconst FORM_ENDPOINT='';\nconst f=document.getElementById('f'),")
rep("  err.textContent='';ok.classList.add('on');f.reset();\n});",
"""  err.textContent='';
  if(!FORM_ENDPOINT){ok.classList.add('on');f.reset();return}
  const btn=f.querySelector('button[type=submit]');btn.disabled=true;
  fetch(FORM_ENDPOINT,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}})
   .then(r=>{if(!r.ok)throw 0;ok.classList.add('on');f.reset()})
   .catch(()=>{err.textContent=zh?'提交失败，请稍后重试或通过微信联系我们。':'Sending failed. Please try again or contact us on WeChat.'})
   .finally(()=>{btn.disabled=false});
});""")
rep('<div class="ok" id="ok" role="status"><span lang="zh">已收到（原型演示）。正式上线后，此表单会发送到您的业务邮箱。</span><span lang="en">Received (prototype demo). Once live, this form will deliver to your business inbox.</span></div>',
'<div class="ok" id="ok" role="status"><span lang="zh">已收到，谢谢！我们会在 3 个工作日内回复。</span><span lang="en">Thank you, we received your request and will reply within 3 business days.</span></div>')
rep('<div class="proto">','<!-- PREVIEW BANNER: delete this line after native Mandarin review --><div class="proto">')
rep('<span lang="zh">原型预览：中文文案待母语审校，表单尚未连接。</span><span lang="en">Prototype preview: Chinese copy awaits native review; the form is not connected yet.</span>','<span lang="zh">预览版：中文文案待母语审校。</span><span lang="en">Preview: Chinese copy awaits native review.</span>')
s=s.replace('<form id="f" novalidate>','<form id="f" novalidate method="post">')
open(sys.argv[2],'w').write(s)
