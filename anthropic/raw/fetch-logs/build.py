
import sys,os,re,json,hashlib,time,html as H
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import conv, extract
D=sys.argv[1]
TODAY=time.strftime('%Y-%m-%d',time.gmtime())
urls=[]
for f in ('urls-anthropic.txt','urls-claude.txt','urls-extra.txt'):
    p=D+'/scripts/'+f
    if os.path.exists(p): urls+=[l.strip() for l in open(p) if l.strip()]
alt=json.load(open(D+'/scripts/alt-routes.json')) if os.path.exists(D+'/scripts/alt-routes.json') else {}
def raw(u):
    h=hashlib.sha1(u.encode()).hexdigest()
    mp=D+'/raw/http/'+h+'.json'
    if not os.path.exists(mp): return None,None
    return json.load(open(mp)), open(D+'/raw/http/'+h+'.body',encoding='utf-8',errors='replace').read()
def metalist(root):
    out={}
    dl=conv.find(root,lambda n:n.tag=='dl' and 'Metalist' in n.cls())
    if not dl: return out
    k=None
    for n in dl.iter():
        if n.tag=='dt': k=conv.ws(n.text()).strip()
        elif n.tag=='dd' and k: out[k]=conv.ws(n.text()).strip(); k=None
    return out
def kind_of(u,b,ml):
    p=u.split('/',3)[3] if u.count('/')>=3 else ''
    host=u.split('/')[2]
    if host.endswith('anthropic.com'):
        if p.startswith('news/'): return 'news'
        if p.startswith('research/'):
            return 'engineering' if ml.get('Team','').strip().lower()=='engineering' else 'research'
        if re.match(r'claude-[a-z-]+-\d+-\d+$',p): return 'news'
        return 'other'
    if host=='claude.dev': return 'blog'
    if p.startswith('resources/articles/'): return 'resource-article'
    if p.startswith('resources/guides/'): return 'resource-guide'
    if p.startswith('customers/'): return 'customer-story'
    return 'other'
ANTH_OTHER_OK=re.compile(r'^https://www\.anthropic\.com/(features/|institute/|claude-[a-z-]+-\d+-\d+$)')
recs=[]; notob=[]; seen={}; DROPS={}
for f in ('pages',):
    pass
for u in urls:
    m,b=raw(u); route='direct'
    if u in alt:
        route=alt[u]['route']; m={'status':alt[u].get('status',200),'final':alt[u].get('final',u),'url':u}; b=open(alt[u]['file'],encoding='utf-8',errors='replace').read()
    if m is None: notob.append({'url':u,'reason':'not fetched'}); continue
    if m['status']!=200 or not b.strip():
        notob.append({'url':u,'reason':'http %s %s'%(m['status'],m.get('err') or '')}); continue
    final=m.get('final') or u
    pass
    cu=final
    if cu in seen:
        notob.append({'url':u,'reason':'duplicate of %s (redirect)'%cu,'skip':True}); continue
    try:
        r=extract.extract(cu,b)
    except Exception as e:
        notob.append({'url':u,'reason':'extract error %r'%e}); continue
    root=conv.parse(b)
    ml=metalist(root)
    k=kind_of(cu,b,ml)
    types=[t for t in r['types'] if t]
    if k in ('news','research','engineering') and re.search(r'anthropic\.com/(news|research)/',cu) and not any(t in ('Article','NewsArticle','BlogPosting') for t in types):
        notob.append({'url':u,'reason':'out of scope: listing page, no article (ld+json types %s)'%types,'skip':True}); continue
    if k=='other' and 'anthropic.com' in cu and not ANTH_OTHER_OK.search(cu):
        types=[t for t in r['types'] if t]
        if not any(t in ('Article','NewsArticle','BlogPosting') for t in types):
            notob.append({'url':u,'reason':'out of scope: not an article page (ld+json types %s)'%types,'skip':True}); continue
    md=r['md']
    for d in r['dropped']:
        DROPS.setdefault((cu.split('/')[2]+' '+re.sub(r'\b[A-Za-z0-9_-]{6}_|-module-scss-module__\w{6}__','',d[1])[:50],d[0]),[]).append((d[3],d[2][:60],cu))
    if r.get('fallback'): route=route+'+'+r['fallback']
    textlen=len(re.sub(r'\s+',' ',re.sub(r'!\[[^\]]*\]\([^)]*\)|\]\([^)]*\)','',md)))
    segs=cu.rstrip('/').split('/')
    slug=segs[-1] or 'index'
    if re.match(r'https://claude\.com/resources/(guides|articles)/[^/]+/.+',cu): slug=segs[-2]+'--'+segs[-1]
    slug=re.sub(r'[^A-Za-z0-9._-]+','-',slug)
    path='pages/%s/%s.md'%(k,slug)
    i=2
    while path in seen.values(): path='pages/%s/%s-%d.md'%(k,slug,i); i+=1
    seen[cu]=path
    date=r['date']
    if date and re.match(r'\d{4}-\d\d-\d\dT00:00:00(\.000)?Z$',date): date=date[:10]
    fm='---\ntitle: %s\nurl: %s\nkind: %s\ndate_published: %s\ndate_copied: %s\nroute: %s\n---\n\n'%(json.dumps(r['title'],ensure_ascii=False),cu,k,json.dumps(date) if date else 'null',TODAY,route)
    os.makedirs(os.path.dirname(D+'/'+path),exist_ok=True)
    sha=hashlib.sha256(md.encode()).hexdigest()
    open(D+'/'+path,'w',encoding='utf-8').write(fm+md)
    rec={'url':cu,'kind':k,'title':r['title'],'date_published':date,'route':route,'http_status':m['status'],'sha256':sha,'path':path,'md_bytes':len(md.encode()),'text_chars':textlen}
    if u!=cu: rec['requested_url']=u
    if ml.get('Category'): rec['category']=ml['Category']
    if ml.get('Team'): rec['team']=ml['Team']
    recs.append(rec)
recs.sort(key=lambda x:x['url'])
with open(D+'/scripts/drops.txt','w') as f:
    for k,v in sorted(DROPS.items(),key=lambda x:-sum(y[0] for y in x[1])):
        f.write('%6d %4d %s | e.g. %s\n'%(sum(y[0] for y in v),len(v),k,v[0]))
with open(D+'/index.jsonl','w') as f:
    for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
json.dump(notob,open(D+'/scripts/notob.json','w'),indent=1)
import collections
print('pages',len(recs),collections.Counter(r['kind'] for r in recs),collections.Counter(r['route'] for r in recs))
print('notob',len(notob),collections.Counter(n['reason'].split(':')[0][:40] for n in notob))
small=[(r['text_chars'],r['url']) for r in recs if r['text_chars']<1500]
print('small',sorted(small)[:40])
print('nodate',sum(1 for r in recs if not r['date_published']),collections.Counter(r['kind'] for r in recs if not r['date_published']))
