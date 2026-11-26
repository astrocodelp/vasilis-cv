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
files='index.html portfolio.html 404.html styles.css skill.css script.js me.jpg og.jpg favicon.svg llms.txt robots.txt sitemap.xml vercel.json README.md BRIEF.md SKILL.md .well-known/agent-skills/index.json .well-known/agent-skills/vasilis-cv/SKILL.md skills/vasilis-cv/SKILL.md'.split()
print('missing:',[f for f in files if not os.path.exists(root+f)])
