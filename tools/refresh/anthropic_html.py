"""Convert a fetched page of www.anthropic.com, claude.com or claude.dev into a copy of anthropic/writing/
(specs/anthropic.md R5): the converter of the collection of 2026-12-05 (anthropic/raw/fetch-logs/conv.py,
extract.py and build.py, and its pt.py), gathered into one module with its logic unchanged, so that a page
the publisher did not change converts to the bytes of its copy; but for one case added on 2026-12-25: a chart
of a figure that is drawn only in <svg> gives its label (specs/refresh.md R11).

  page(url, body, date, route) -> {state: ok, kind, slug, title, date_published, data, route}
                                  or {state: excluded, reason} (a listing or a page that is no article)

parse/to_md: an HTML tree and its Markdown; extract: the article node of each site, its title, date and
Markdown (the RSC payload of a Next.js page as a fallback where the HTML holds little text); page: the
kind, the slug, the date and the front matter of the copy. Python 3, standard library only.
"""
import html as H
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, parse_qs

# ---------------------------------------------------------------- HTML to Markdown (conv.py)

BT=chr(96)
VOID={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr','param'}
class N:
    __slots__=('tag','a','ch','p')
    def __init__(s,tag,a,p): s.tag=tag; s.a=a; s.ch=[]; s.p=p
    def cls(s): return s.a.get('class') or ''
    def text(s): return ''.join(c if isinstance(c,str) else c.text() for c in s.ch)
    def iter(s):
        yield s
        for c in s.ch:
            if isinstance(c,N): yield from c.iter()
class TB(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.root=N('#root',{},None); s.cur=s.root
    def handle_starttag(s,t,a):
        n=N(t,{k:(v if v is not None else '') for k,v in a},s.cur); s.cur.ch.append(n)
        if t not in VOID: s.cur=n
    def handle_startendtag(s,t,a):
        n=N(t,{k:(v if v is not None else '') for k,v in a},s.cur); s.cur.ch.append(n)
    def handle_endtag(s,t):
        if t in VOID: return
        x=s.cur
        while x is not None and x.tag!=t: x=x.p
        if x is not None and x.p is not None: s.cur=x.p
    def handle_data(s,d): s.cur.ch.append(d)
def parse(h):
    t=TB(); t.feed(h); t.close(); return t.root
def find(root,pred):
    for n in root.iter():
        if pred(n): return n
def findall(root,pred): return [n for n in root.iter() if pred(n)]
DROPTAGS={'script','style','noscript','svg','button','form','input','select','textarea','nav','template','head','title','meta','link','dialog'}
SILENT={'script','style','svg','template','noscript','head','meta','link'}
BLOCK={'p','div','section','article','main','header','footer','aside','ul','ol','li','h1','h2','h3','h4','h5','h6','pre','blockquote','table','figure','figcaption','hr','dl','dt','dd','details','summary','center','iframe','video'}
def ws(s): return re.sub(r'[ \t\r\n\f]+',' ',s)
class MD:
    def __init__(s,base,drop=None):
        s.base=base; s.drop=drop or (lambda n: False); s.dropped=[]
    def skip(s,c):
        if c.tag in DROPTAGS or s.drop(c) or (c.tag=='a' and 'data-cta-position' in c.a and 'utton' in c.cls()):
            if c.tag not in SILENT: s.dropped.append((c.tag,c.cls()[:70],ws(c.text()).strip()[:80],len(ws(c.text()).strip())))
            return True
        return False
    def absu(s,u):
        u=(u or '').strip()
        if not u or u.startswith(('javascript:','data:')): return None
        if u.startswith('#'): return s.base.split('#')[0]+u
        return urljoin(s.base,u)
    def img(s,n):
        src=n.a.get('src') or ''
        if (not src or src.startswith('data:')):
            for k in ('data-src','data-lazy-src'):
                if n.a.get(k): src=n.a[k]
        if (not src or src.startswith('data:')) and n.a.get('srcset'):
            src=n.a['srcset'].split(',')[-1].strip().split(' ')[0]
        if '/_next/image' in src and 'url=' in src:
            q=parse_qs(urlparse(src).query); src=q.get('url',[src])[0]
        u=s.absu(src)
        if not u: return ''
        alt=ws(n.a.get('alt','')).strip().replace('[','(').replace(']',')')
        return '![%s](%s)'%(alt,u.replace(' ','%20'))
    def inline(s,n,pre=False):
        out=[]
        for c in n.ch:
            if isinstance(c,str): out.append(c if pre else ws(c)); continue
            if s.skip(c): continue
            t=c.tag
            if t=='br': out.append('\n' if pre else '  \n'); continue
            if t=='img': out.append(s.img(c)); continue
            inner=s.inline(c,pre)
            x=inner.strip()
            lead=' ' if inner[:1].isspace() else ''; trail=' ' if inner[-1:].isspace() else ''
            if t in ('strong','b'): out.append(lead+'**%s**'%x+trail if x else inner)
            elif t in ('em','i','cite','dfn'): out.append(lead+'*%s*'%x+trail if x else inner)
            elif t in ('code','kbd','samp','tt') and not pre:
                y=inner.replace('\n',' ')
                if y.strip(): out.append((BT*2+' %s '+BT*2)%y if BT in y else (BT+'%s'+BT)%y)
            elif t=='a':
                u=s.absu(c.a.get('href'))
                if u and x and not x.startswith('!['): out.append(lead+'[%s](%s)'%(x,u.replace(' ','%20').replace('(','%28').replace(')','%29'))+trail)
                else: out.append(inner)
            elif t=='sup': out.append('^%s'%x if x else '')
            elif t in ('s','del','strike'): out.append('~~%s~~'%x if x else '')
            else: out.append(inner)
        return ''.join(out)
    def has_block(s,n):
        for c in n.ch:
            if isinstance(c,N) and (c.tag in BLOCK or s.has_block(c)): return True
        return False
    def blocks(s,n,depth=0):
        out=[]; buf=[]
        def flush():
            if buf:
                t=''.join(buf).strip()
                t=re.sub(r'[ ]*  \n[ ]*','  \n',t)
                if t: out.append(t)
                buf.clear()
        for c in n.ch:
            if isinstance(c,str): buf.append(ws(c)); continue
            if s.skip(c): continue
            t=c.tag
            if t=='br': buf.append('  \n'); continue
            if t=='img': buf.append(s.img(c)); continue
            if t not in BLOCK and not s.has_block(c):
                w=N('#w',{},None); w.ch=[c]; buf.append(s.inline(w)); continue
            flush(); out.extend(s.block(c,depth))
        flush()
        return out
    def block(s,c,depth):
        t=c.tag
        if re.fullmatch(r'h[1-6]',t):
            x=ws(c.a.get('aria-label') or '').strip() or ws(s.inline(c)).strip()
            x=re.sub(r'^\*\*(.*)\*\*$',r'\1',x).strip()
            return ['#'*int(t[1])+' '+x] if x else []
        if t=='p' or (t not in BLOCK and not s.has_block(c)):
            x=s.inline(c).strip()
            x=re.sub(r'[ ]*  \n[ ]*','  \n',x)
            return [x] if x else []
        if t=='pre':
            code=s.pretext(c)
            if not code.strip(): return []
            m=re.search(r'(?:language|lang)-([\w+#-]+)',' '.join(x.cls() for x in c.iter())) 
            lang=m.group(1) if m else (c.a.get('data-language') or '')
            fence=BT*3
            while fence in code: fence+=BT
            return [fence+lang+'\n'+code.strip('\n')+'\n'+fence]
        if t in ('ul','ol'):
            items=[]; st=c.a.get('start') or '1'; i=int(st) if st.isdigit() else 1
            for li in c.ch:
                if not isinstance(li,N): continue
                if s.skip(li): continue
                if li.tag!='li': items.extend(s.block(li,depth)); continue
                bl=s.blocks(li,depth+1)
                if not bl: continue
                mark=('%d. '%i) if t=='ol' else '- '; i+=1
                pad=' '*len(mark)
                txt='\n\n'.join(bl).split('\n')
                items.append('\n'.join([mark+txt[0]]+[(pad+l if l.strip() else '') for l in txt[1:]]))
            return ['\n'.join(items)] if items else []
        if t=='blockquote':
            bl=s.blocks(c,depth)
            if not bl: return []
            return ['\n'.join(('> '+l) if l.strip() else '>' for l in '\n\n'.join(bl).split('\n'))]
        if t=='table': return s.table(c)
        if t=='hr': return ['---']
        if t=='dl':
            out=[]
            for x in c.iter():
                if x is c: continue
                if x.tag=='dt':
                    y=ws(s.inline(x)).strip()
                    if y: out.append('**%s**'%y)
                elif x.tag=='dd': out.extend(s.blocks(x,depth))
            return out
        if t=='figcaption':
            bl=s.blocks(c,depth)
            return ['*%s*'%ws(' '.join(bl)).strip()] if bl else []
        if t in ('iframe','video'):
            srcn=find(c,lambda z:z.tag=='source' and z.a.get('src'))
            u=s.absu(c.a.get('src') or (srcn.a.get('src') if srcn else ''))
            if u:
                lab='Embedded video' if (t=='video' or re.search(r'youtube|vimeo|wistia|loom|youtu\.be',u)) else 'Embedded content'
                return ['[%s%s](%s)'%(lab,(': '+ws(c.a.get('title')).strip()) if c.a.get('title') else '',u)]
            return []
        if t=='summary':
            x=ws(s.inline(c)).strip(); return ['**%s**'%x] if x else []
        bl=s.blocks(c,depth)
        # a chart drawn only in <svg>: its numbers stand in the label for screen readers, nowhere else
        lab=ws(c.a.get('aria-label') or '').strip()
        if not bl and lab and c.a.get('role')=='img' and s.in_figure(c): return ['[Figure: %s]'%lab]
        return bl
    def in_figure(s,n):
        while n is not None:
            if n.tag=='figure': return True
            n=n.p
        return False
    def pretext(s,c):
        parts=[]
        def walk(n):
            for x in n.ch:
                if isinstance(x,str): parts.append(x)
                elif x.tag=='br': parts.append('\n')
                elif x.tag in DROPTAGS: continue
                else:
                    blk = x.tag in ('div','p','li') or re.search(r'(^| )(code-line|line|token-line|ec-line)( |$)',x.cls())
                    walk(x)
                    if blk and parts and not parts[-1].endswith('\n'): parts.append('\n')
        walk(c)
        return ''.join(parts)
    def table(s,c):
        rows=[]
        for tr in c.iter():
            if tr.tag!='tr': continue
            cells=[]
            for td in tr.ch:
                if isinstance(td,N) and td.tag in ('td','th'):
                    bl=s.blocks(td)
                    cells.append(' <br> '.join(b.replace('\n',' ') for b in bl).replace('|','\\|').strip())
                    cs=td.a.get('colspan') or '1'
                    cells.extend(['']*((int(cs) if cs.isdigit() else 1)-1))
            if cells: rows.append(cells)
        if not rows: return []
        w=max(len(r) for r in rows)
        rows=[r+['']*(w-len(r)) for r in rows]
        lines=['| '+' | '.join(rows[0])+' |','|'+'|'.join(['---']*w)+'|']+['| '+' | '.join(r)+' |' for r in rows[1:]]
        cap=find(c,lambda z:z.tag=='caption')
        return (['*%s*'%ws(cap.text()).strip()] if cap else [])+['\n'.join(lines)]
def to_md(node,base,drop=None):
    m=MD(base,drop)
    md='\n\n'.join(b for b in m.blocks(node) if b.strip())
    md=re.sub(r'\n{3,}','\n\n',md)
    return md.strip()+'\n', m.dropped


# ---------------------------------------------------------------- the RSC payload of a Next.js page (pt.py)

def rsc_payload(b):
    parts=[]
    for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)',b):
        try: parts.append(json.loads(m.group(1)))
        except Exception: pass
    return ''.join(parts)
def rsc_find_body(P):
    best=None
    txt=P
    for layer in range(4):
        for m in re.finditer(r'"chapters":\[',txt):
            try: v,_=json.JSONDecoder().raw_decode(txt,m.end()-1)
            except Exception: continue
            if isinstance(v,list) and v and all(isinstance(x,dict) and isinstance(x.get('content'),list) for x in v):
                flat=[]
                for ch in v:
                    if ch.get('title'): flat.append({'_type':'block','style':'h2','children':[{'text':ch['title']}]})
                    flat.extend(ch['content'])
                n=len(json.dumps(flat))
                if not best or n>best[0]: best=(n,flat)
        for m in re.finditer(r'"(?:body|content)":\[',txt):
            try:
                v,_=json.JSONDecoder().raw_decode(txt,m.end()-1)
            except Exception: continue
            if isinstance(v,list) and v and all(isinstance(x,dict) for x in v) and any(x.get('_type')=='block' for x in v):
                n=len(json.dumps(v))
                if not best or n>best[0]: best=(n,v)
        if best: return best[1]
        txt=txt.replace('\\\\','\x00').replace('\\"','"').replace('\x00','\\')
    return None
def rsc_spans(block):
    defs={d.get('_key'):d for d in block.get('markDefs') or []}
    out=[]
    for s in block.get('children') or []:
        t=s.get('text','') if isinstance(s,dict) else ''
        if not t: continue
        lead=len(t)-len(t.lstrip()); trail=len(t)-len(t.rstrip()); core=t.strip()
        if not core: out.append(t); continue
        for mk in s.get('marks') or []:
            if mk=='strong': core='**%s**'%core
            elif mk=='em': core='*%s*'%core
            elif mk=='code': core=chr(96)+core+chr(96)
            elif mk=='strike-through': core='~~%s~~'%core
            elif mk in defs and defs[mk].get('href'): core='[%s](%s)'%(core,defs[mk]['href'])
        out.append(t[:lead]+core+(t[len(t)-trail:] if trail else ''))
    return ''.join(out).replace('\n','  \n')
def rsc_strings(o,keys=('title','user','text','caption','alt','quote','attribution','name','label','body','message','time')):
    out=[]
    if isinstance(o,dict):
        if o.get('_type')=='block': return [rsc_spans(o)]
        for k,v in o.items():
            if k in ('_key','_type','_ref','asset','markDefs','style','mimeType','url','href'): continue
            if isinstance(v,str) and k in keys and v.strip(): out.append(v.strip())
            elif isinstance(v,(dict,list)): out.extend(rsc_strings(v,keys))
    elif isinstance(o,list):
        for x in o: out.extend(rsc_strings(x,keys))
    return out
def rsc_to_md(body):
    out=[]; listbuf=[]
    def flush():
        if listbuf: out.append('\n'.join(listbuf)); listbuf.clear()
    for b in body:
        if b.get('_type')=='block':
            txt=rsc_spans(b).strip()
            if not txt: continue
            if b.get('listItem'):
                lvl=int(b.get('level') or 1)
                listbuf.append('  '*(lvl-1)+('1. ' if b['listItem']=='number' else '- ')+txt); continue
            flush()
            st=b.get('style') or 'normal'
            m=re.fullmatch(r'h([1-6])',st)
            if m: out.append('#'*int(m.group(1))+' '+txt.replace('  \n',' '))
            elif st=='blockquote': out.append('\n'.join('> '+l for l in txt.split('\n')))
            else: out.append(txt)
        else:
            flush()
            if b.get('_type') in ('code','codeBlock') and b.get('code'):
                out.append(chr(96)*3+(b.get('language') or '')+'\n'+b['code']+'\n'+chr(96)*3); continue
            ss=rsc_strings(b)
            ss=[x for i,x in enumerate(ss) if x not in ss[:i]]
            if ss: out.append('\n\n'.join(ss))
    flush()
    return '\n\n'.join(out)


# ---------------------------------------------------------------- the article of a page (extract.py)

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
        if n.tag=='header' and not find(n,lambda z:z.tag=='h1') and not n.cls().startswith(('hero','_')) and len(ws(n.text()))<200: return True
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
    root=parse(b)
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
    t_h1=ws(h1.text()).strip() if h1 else None
    if t_h1 and sum(ch.isalnum() for ch in t_h1)<0.3*len(t_h1): t_h1=None
    ogt=meta(b,'og:title')
    if ogt: ogt=re.sub(r'\s*[\\|]\s*(Anthropic|Claude)\s*$','',ogt).strip()
    m_title = re.search(r'<title>(.*?)</title>', b, re.S)
    title = (title or ogt or t_h1) if 'anthropic.com' in host else (t_h1 or title or ogt)
    title = title or (m_title.group(1).strip() if m_title else '')
    title = H.unescape(title or '')
    date=date or meta(b,'article:published_time')
    if not date:
        m=re.search(r'\\"publishedOn\\":\\"([0-9-]+)\\"',b) or re.search(r'"publishedOn":"([0-9-]+)"',b)
        if m: date=m.group(1)
    if not date:
        t=find(node,lambda n:n.tag=='time')
        if t: date=t.a.get('datetime') or ws(t.text()).strip()
    md,dropped=to_md(node,url,drop)
    fallback=None
    plain=len(re.sub(r'\s+',' ',md))
    if plain<1500 and 'anthropic.com' in host:
        body=rsc_find_body(rsc_payload(b))
        if body:
            md2=rsc_to_md(body)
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
    empty_body = not re.sub(r'^[#\s]+$', '', md or '').strip()
    if not re.search(r'(?m)^# ',md):
        md='# '+title+'\n\n'+md
    return {'title':title,'date':date,'md':md,'dropped':dropped,'types':[x.get('@type') for x in lj],'fallback':fallback,'empty_body':empty_body}


# ---------------------------------------------------------------- the copy of a page (build.py)

def metalist(root):
    out={}
    dl=find(root,lambda n:n.tag=='dl' and 'Metalist' in n.cls())
    if not dl: return out
    k=None
    for n in dl.iter():
        if n.tag=='dt': k=ws(n.text()).strip()
        elif n.tag=='dd' and k: out[k]=ws(n.text()).strip(); k=None
    return out


def kind_of(u,b,ml):
    p=u.split('/',3)[3] if u.count('/')>=3 else ''
    host=u.split('/')[2]
    if host.endswith('anthropic.com'):
        if p.startswith('news/'): return 'news'
        if p.startswith('research/'):
            return 'engineering' if ml.get('Team','').strip().lower()=='engineering' else 'research'
        if re.match(r'claude-[a-z-]+-\d+-\d+(-and-[a-z-]+-\d+-\d+)*$',p): return 'news'
        return 'other'
    if host=='claude.dev': return 'blog'
    if p.startswith('resources/articles/'): return 'resource-article'
    if p.startswith('resources/guides/'): return 'resource-guide'
    if p.startswith('customers/'): return 'customer-story'
    return 'other'


ANTH_OTHER_OK=re.compile(r'^https://www\.anthropic\.com/(features/|institute/|claude-[a-z-]+-\d+-\d+(-and-[a-z-]+-\d+-\d+)*$)')


def slug_of(cu):
    """The file name of the copy of cu: its last segment; a guide's chapter <guide>--<chapter>."""
    segs=cu.rstrip('/').split('/')
    slug=segs[-1] or 'index'
    if re.match(r'https://claude\.com/resources/(guides|articles)/[^/]+/.+',cu): slug=segs[-2]+'--'+segs[-1]
    return re.sub(r'[^A-Za-z0-9._-]+','-',slug)


def page(cu, raw, date, route='direct'):
    """The copy of the page cu (the URL its redirects ended at), fetched as the bytes raw, copied on date."""
    b=raw.decode('utf-8',errors='replace')
    if not re.search(r'</(?:html|body)\s*>', b, re.I):
        return {'state':'failed','reason':'truncated html (no closing body/html tag)'}
    r=extract(cu,b)
    md=r['md']
    if not (r.get('title') or '').strip() or r.get('empty_body') or not re.sub(r'^[#\s]+$', '', md or '').strip():
        return {'state':'failed','reason':'empty page (missing title or body)','retryable':True}
    root=parse(b)
    ml=metalist(root)
    k=kind_of(cu,b,ml)
    types=[t for t in r['types'] if t]
    if k in ('news','research','engineering') and re.search(r'anthropic\.com/(news|research)/',cu) and not any(t in ('Article','NewsArticle','BlogPosting') for t in types):
        return {'state':'excluded','reason':'out of scope: listing page, no article (ld+json types %s)'%types}
    if k=='other' and 'anthropic.com' in cu and not ANTH_OTHER_OK.search(cu):
        if not any(t in ('Article','NewsArticle','BlogPosting') for t in types):
            return {'state':'excluded','reason':'out of scope: not an article page (ld+json types %s)'%types}
    if r.get('fallback'): route=route+'+'+r['fallback']
    d=r['date']
    if d and re.match(r'\d{4}-\d\d-\d\dT00:00:00(\.000)?Z$',d): d=d[:10]
    fm='---\ntitle: %s\nurl: %s\nkind: %s\ndate_published: %s\ndate_copied: %s\nroute: %s\n---\n\n'%(json.dumps(r['title'],ensure_ascii=False),cu,k,json.dumps(d) if d else 'null',date,route)
    return {'state':'ok','kind':k,'slug':slug_of(cu),'title':r['title'],'date_published':d,'route':route,
            'data':(fm+md).encode('utf-8')}
