from html.parser import HTMLParser
import os,hashlib
import os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.on=0; s.buf=[]
    def handle_starttag(s,t,a):
        if t=='code' and ('id','skill-code') in a: s.on=1; s.d=0
        elif s.on and t=='span': s.d+=1
    def handle_endtag(s,t):
        if s.on:
            if t=='span': s.d-=1
            elif t=='code': s.on=0
    def handle_data(s,d):
        if s.on: s.buf.append(d)
p=P(); p.feed(open(root+'index.html',encoding='utf-8').read())
raw=open(root+'SKILL.md',encoding='utf-8').read()
print('inline equal:',''.join(p.buf)==raw)
for f in ['skills/vasilis-cv/SKILL.md','.well-known/agent-skills/vasilis-cv/SKILL.md']:
    print(f, open(root+f,'rb').read()==open(root+'SKILL.md','rb').read())
files='index.html portfolio.html 404.html styles.css skill.css script.js me.jpg og.jpg favicon.svg llms.txt robots.txt sitemap.xml vercel.json README.md apple-touch-icon.png favicon-32.png llms-full.txt scripts/site.txt SKILL.md .well-known/agent-skills/index.json .well-known/agent-skills/vasilis-cv/SKILL.md skills/vasilis-cv/SKILL.md'.split()
print('missing:',[f for f in files if not os.path.exists(root+f)])

import re,json,html
def rd(f): return open(root+f,encoding='utf-8').read()
SITE=rd('scripts/site.txt').strip()
body=re.sub(r'\A---\n.*?\n---\n','',raw,count=1,flags=re.S).lstrip('\n')
print('llms-full has body:',body in rd('llms-full.txt'))
def graph(h):
    m=re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h,flags=re.S)
    return [json.loads(x) for x in m]
ok_all=True
for f,url in [('index.html',SITE+'/'),('portfolio.html',SITE+'/portfolio')]:
    h=rd(f); g=graph(h)
    n1=len(re.findall(r'<h1[ >]',h)); nc=len(re.findall(r'rel="canonical"',h)); nd=len(re.findall(r'<meta name="description"',h))
    can=re.search(r'rel="canonical" href="([^"]+)"',h).group(1)
    print(f,'jsonld blocks',len(g),'h1',n1,'canonical',nc,can==url,'description',nd, 'no-remote', 'remote' not in h.lower())
    ok_all&=bool(g) and n1==1 and nc==1 and nd==1 and can==url
h=rd('portfolio.html')
faq=re.search(r'<dl class="faq">(.*?)</dl>',h,flags=re.S).group(1)
tx=lambda x: html.unescape(re.sub(r'<[^>]+>','',x)).strip()
vis=[(tx(q),tx(a)) for q,a in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>',faq,flags=re.S)]
fp=[n for n in graph(h)[0]['@graph'] if n['@type']=='FAQPage'][0]
ld=[(q['name'],q['acceptedAnswer']['text']) for q in fp['mainEntity']]
print('faq json-ld equals visible:',vis==ld and len(vis)==3)
print('404 noindex:','noindex' in rd('404.html'))
print('sitemap/robots on site:',SITE+'/portfolio' in rd('sitemap.xml') and SITE+'/sitemap.xml' in rd('robots.txt'))
print('all pages ok:',ok_all)
