
import re, html as H, json
from html.parser import HTMLParser
from urllib.parse import urljoin, unquote, urlparse, parse_qs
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
        return s.blocks(c,depth)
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
