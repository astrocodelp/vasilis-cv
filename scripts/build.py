import re,html
import os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
t=open(root+'SKILL.md',encoding='utf-8').read()
lines=t.splitlines(keepends=True)
def esc(s): return html.escape(s,quote=False)
def bold(s):
    out=[];pos=0
    for m in re.finditer(r'\*\*(.+?)\*\*',s):
        out.append(esc(s[pos:m.start()])); out.append('<span class="t-b">'+esc(m.group(0))+'</span>'); pos=m.end()
    out.append(esc(s[pos:])); return ''.join(out)
fm=0;res=[]
for i,l in enumerate(lines):
    body=l.rstrip('\n'); nl=l[len(body):]
    if body=='---':
        fm+=1; h='<span class="t-m">---</span>'
    elif fm==1:
        k,sep,v=body.partition(': ')
        h='<span class="t-k">'+esc(k)+'</span>'+esc(sep)+'<span class="t-v">'+esc(v)+'</span>'
    elif body.startswith('#'):
        h='<span class="t-h">'+esc(body)+'</span>'
    elif body.startswith('- '):
        h='<span class="t-m">-</span>'+bold(body[1:])
    else:
        h=bold(body)
    d=min(200+i*18,700)
    res.append('<span class="ln" style="--d:%dms">%s%s</span>'%(d,h,nl))
tpl=open(''+root+'scripts/index.template.html',encoding='utf-8').read()
open(root+'index.html','w',encoding='utf-8').write(tpl.replace('{{LINES}}',''.join(res)))

# ---- SEO / GEO outputs -------------------------------------------------
import json,shutil
SITE=open(root+'scripts/site.txt',encoding='utf-8').read().strip().rstrip('/')
EMAIL=re.search(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+',t).group(0)
LI='https://www.linkedin.com/in/billdrosatos/'; GH='https://github.com/drosi94'
P=SITE+'/#person'; A=SITE+'/#astrocode'; W=SITE+'/#website'
def ref(i): return {'@id':i}
def svc(name,stype):
    return {'@type':'Offer','itemOffered':{'@type':'Service','name':name,'serviceType':stype,'provider':ref(A)}}
shared=[
 {'@type':'Person','@id':P,'name':'Vasileios Drosatos','alternateName':['Vasilis Drosatos','Bill Drosatos'],
  'givenName':'Vasileios','familyName':'Drosatos','jobTitle':'AI Engineering Lead and Founder',
  'description':'AI engineering lead and founder in Athens with 10 years in software engineering. Builds agentic systems, LLM applications and RAG, and consults through his company Astro Code.',
  'image':SITE+'/me.jpg','url':SITE+'/portfolio','email':'mailto:'+EMAIL,
  'address':{'@type':'PostalAddress','addressLocality':'Athens','addressCountry':'GR'},
  'nationality':{'@type':'Country','name':'Greece'},'knowsLanguage':['el','en'],
  'knowsAbout':['AI agents','Agentic workflows','Multi-agent systems','Large language models','Retrieval-augmented generation','Model evaluation','Human-in-the-loop systems','LangGraph','LangChain','Vercel AI SDK','TypeScript','React','Next.js','Node.js','Python','Rust','Sui','Sui Move','Walrus'],
  'alumniOf':[{'@type':'CollegeOrUniversity','name':'Harokopio University of Athens'},{'@type':'CollegeOrUniversity','name':'Athens University of Economics and Business'}],
  'worksFor':ref(A),'sameAs':[LI,GH]},
 {'@type':'ProfessionalService','@id':A,'name':'Astro Code','url':'https://astrocode.tech',
  'sameAs':['https://www.linkedin.com/company/astro-code-tech/','https://github.com/astrocodelp'],'founder':ref(P),
  'address':{'@type':'PostalAddress','addressLocality':'Athens','addressCountry':'GR'},'areaServed':'Worldwide',
  'description':'Consulting company that designs and builds AI agents, workflow automation and AI products for companies.',
  'knowsAbout':['AI agents','Workflow automation','AI strategy'],
  'hasOfferCatalog':{'@type':'OfferCatalog','name':'AI agent services','itemListElement':[
    svc('Custom AI agent development','AI agent development'),svc('AI workflow automation','Workflow automation'),
    svc('AI strategy and architecture consulting','AI consulting'),svc('AI MVP and prototype development','MVP development')]}},
 {'@type':'Organization','@id':SITE+'/#stellarfirm','name':'StellarFirm','url':'https://stellarfirm.ai',
  'description':'AI agent platform and agent-to-agent marketplace for outsourcing work, with a Web3 settlement layer in Sui Move smart contracts. Member of NVIDIA Inception.','founder':ref(P)},
 {'@type':'Organization','@id':SITE+'/#rollout','name':'Rollout','url':'https://rollout.video','founder':ref(P)},
 {'@type':'WebSite','@id':W,'url':SITE+'/','name':'Vasilis Drosatos','publisher':ref(P),'inLanguage':'en'},
]
def profile(url): return {'@type':'ProfilePage','@id':url+'#profilepage','url':url,'mainEntity':ref(P),'about':ref(P),'isPartOf':ref(W),'dateModified':'2026-12-18'}
def ld(extra): return '<script type="application/ld+json" id="ld">\n'+json.dumps({'@context':'https://schema.org','@graph':extra+shared},ensure_ascii=False,separators=(',',':'))+'\n</script>'
LDRE=r'<script type="application/ld\+json" id="ld">.*?</script>'

# index
ix=open(root+'index.html',encoding='utf-8').read()
ix=re.sub(LDRE,lambda m:ld([profile(SITE+'/')]),ix,flags=re.S)
open(root+'index.html','w',encoding='utf-8').write(ix)

# portfolio: FAQPage generated from the visible FAQ so they cannot drift
pf=open(root+'portfolio.html',encoding='utf-8').read()
faq=re.search(r'<dl class="faq">(.*?)</dl>',pf,flags=re.S).group(1)
def text(h): return html.unescape(re.sub(r'<[^>]+>','',h)).strip()
qa=[{'@type':'Question','name':text(q),'acceptedAnswer':{'@type':'Answer','text':text(a)}}
    for q,a in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>',faq,flags=re.S)]
faqpage={'@type':'FAQPage','@id':SITE+'/portfolio#faq','url':SITE+'/portfolio','mainEntity':qa}
pf=re.sub(LDRE,lambda m:ld([profile(SITE+'/portfolio'),faqpage]),pf,flags=re.S)
open(root+'portfolio.html','w',encoding='utf-8').write(pf)

# llms-full.txt from SKILL.md body
body=re.sub(r'\A---\n.*?\n---\n','',t,count=1,flags=re.S).lstrip('\n')
open(root+'llms-full.txt','w',encoding='utf-8').write(body if body.startswith('# ') else '# Vasilis Drosatos\n\n'+body)

# copies of SKILL.md and the agent-skills index description
for f in ['skills/vasilis-cv/SKILL.md','.well-known/agent-skills/vasilis-cv/SKILL.md']:
    shutil.copyfile(root+'SKILL.md',root+f)
desc=re.search(r'^description: (.*)$',t,flags=re.M).group(1)
ip=root+'.well-known/agent-skills/index.json'
idx=json.load(open(ip,encoding='utf-8')); idx['skills'][0]['description']=desc
open(ip,'w',encoding='utf-8').write(json.dumps(idx,indent=2,ensure_ascii=False))
