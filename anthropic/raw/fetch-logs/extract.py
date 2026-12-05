
import sys,os,re,json,hashlib,html as H
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import conv
from conv import find, findall, N

def ldjson(b):
    out=[]
    for x in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',b,re.S):
        try:
            j=json.loads(x)
        except Exception: continue
        st=[j]
        while st:
            y=st.pop()
            if isinstance(y,list): st.extend(y)
            elif isinstance(y,dict):
                out.append(y)
                if '@graph' in y: st.append(y['@graph'])
    return out
def meta(b,name):
    m=re.search(r'<meta[^>]+(?:property|name)="%s"[^>]+content="([^"]*)"'%re.escape(name),b) or re.search(r'<meta[^>]+content="([^"]*)"[^>]+(?:property|name)="%s"'%re.escape(name),b)
    return H.unescape(m.group(1)) if m else None

def cls_drop(pat):
    rx=re.compile(pat)
    return lambda n: bool(n.cls()) and rx.search(n.cls()) is not None

def anthropic(url,b,root):
    main=find(root,lambda n:n.tag=='main') or find(root,lambda n:n.tag=='body') or root
    art=find(main,lambda n:n.tag=='article' and re.search(r'(^|\s)\w{6}_Article\b',n.cls()))
    node=art or main
    rx=re.compile(r'TableOfContents|side-toc|_Bar\b|Metalist|ConstellationPanel|[Rr]elated|[Nn]ewsletter|[Ss]hare|skipbtn|scrollcue|_overlayNav|_TopicSeeMore')
    def drop(n):
        if n.tag in ('footer','canvas') : return True
        if n.tag=='header' and not find(n,lambda z:z.tag=='h1') and not n.cls().startswith(('hero','_')) and len(conv.ws(n.text()))<200: return True
        c=n.cls()
        return bool(c) and rx.search(c) is not None
    return node, drop

def claude(url,b,root):
    main=find(root,lambda n:n.tag=='main') or root
    rx=re.compile(r'RelatedPosts|[Rr]elated|[Nn]ewsletter|[Ss]hare|[Bb]readcrumb|[Cc]ookie|TableOfContents|[Tt]oc\b|CtaBand|[Ss]ubscribe|_footer|Footer|DetailSidebar|ChapterNav')
    def drop(n):
        if n.tag in ('footer','canvas'): return True
        c=n.cls()
        return bool(c) and rx.search(c) is not None
    return main, drop

def claudedev(url,b,root):
    main=find(root,lambda n:n.tag=='div' and n.cls()=='wrap') or find(root,lambda n:n.tag=='article') or find(root,lambda n:n.tag=='main') or root
    rx=re.compile(r'[Rr]elated|[Nn]ewsletter|[Ss]hare|[Bb]readcrumb|toc\b|TableOfContents|[Ss]ubscribe|^more-sec')
    def drop(n):
        if n.tag in ('footer','canvas','aside'): return True
        c=n.cls(); return bool(c) and rx.search(c) is not None
    return main, drop

def extract(url,b):
    root=conv.parse(b)
    host=url.split('/')[2]
    if 'anthropic.com' in host: node,drop=anthropic(url,b,root)
    elif host=='claude.dev': node,drop=claudedev(url,b,root)
    else: node,drop=claude(url,b,root)
    lj=ldjson(b)
    art=[x for x in lj if str(x.get('@type','')).endswith(('Article','BlogPosting','NewsArticle','Report','WebPage'))]
    title=None; date=None
    for x in art:
        title=title or x.get('headline') or x.get('name'); date=date or x.get('datePublished')
    h1=find(node,lambda n:n.tag=='h1') or find(root,lambda n:n.tag=='h1')
    t_h1=conv.ws(h1.text()).strip() if h1 else None
    if t_h1 and sum(ch.isalnum() for ch in t_h1)<0.3*len(t_h1): t_h1=None
    ogt=meta(b,'og:title')
    if ogt: ogt=re.sub(r'\s*[\\|]\s*(Anthropic|Claude)\s*$','',ogt).strip()
    title=(title or ogt or t_h1) if 'anthropic.com' in host else (t_h1 or title or ogt) or (re.search(r'<title>(.*?)</title>',b,re.S).group(1).strip() if '<title>' in b else '')
    title=H.unescape(title)
    date=date or meta(b,'article:published_time')
    if not date:
        m=re.search(r'\\"publishedOn\\":\\"([0-9-]+)\\"',b) or re.search(r'"publishedOn":"([0-9-]+)"',b)
        if m: date=m.group(1)
    if not date:
        t=find(node,lambda n:n.tag=='time')
        if t: date=t.a.get('datetime') or conv.ws(t.text()).strip()
    md,dropped=conv.to_md(node,url,drop)
    fallback=None
    plain=len(re.sub(r'\s+',' ',md))
    if plain<1500 and 'anthropic.com' in host:
        import pt
        body=pt.find_body(pt.payload(b))
        if body:
            md2=pt.to_md(body)
            if len(md2)>plain*2:
                md=md2; fallback='rsc-payload'
    md=re.sub(r'(?m)^# [^A-Za-z0-9\n]{40,}$','# '+title.replace('\\','\\\\'),md,count=1)
    if not date and 'anthropic.com' in host:
        mm=re.search(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2}), (\d{4})\b',md[:1500])
        if mm:
            mon=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'].index(mm.group(1))+1
            date='%s-%02d-%02d'%(mm.group(3),mon,int(mm.group(2)))
        else:
            mm=re.search(r'\b(January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})\b',md[:400])
            if mm: date='%s-%02d'%(mm.group(2),['January','February','March','April','May','June','July','August','September','October','November','December'].index(mm.group(1))+1)
    md=md.replace(' (opens in new tab)','').replace('(opens in new tab)','')
    md=re.sub(r'(?m)^\d+ min (remaining|read)\n\n?','',md)
    if not re.search(r'(?m)^# ',md):
        md='# '+title+'\n\n'+md
    return {'title':title,'date':date,'md':md,'dropped':dropped,'types':[x.get('@type') for x in lj],'fallback':fallback}

if __name__=='__main__':
    D=sys.argv[1]; u=sys.argv[2]
    h=hashlib.sha1(u.encode()).hexdigest()
    b=open(D+'/raw/http/'+h+'.body',encoding='utf-8',errors='replace').read()
    r=extract(u,b)
    print('TITLE',r['title'],'| DATE',r['date'],'| types',r['types'],'| mdlen',len(r['md']))
    print('DROPPED',r['dropped'][:40])
    n=int(sys.argv[3]) if len(sys.argv)>3 else 3000
    print(r['md'][:n]); print('.....'); print(r['md'][-n:])
