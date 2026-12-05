
import sys, os, json, hashlib, time, urllib.request, urllib.error, gzip, zlib
D=sys.argv[1]; urls=[l.strip() for l in open(sys.argv[2]) if l.strip()]
UA='corpus-collector/1.0 (public archival of published articles; polite, robots-respecting)'
os.makedirs(D+'/raw/http',exist_ok=True)
last={}
for u in urls:
    h=hashlib.sha1(u.encode()).hexdigest()
    mp=f'{D}/raw/http/{h}.json'
    if os.path.exists(mp): continue
    host=urllib.parse.urlparse(u).netloc if False else u.split('/')[2]
    w=1.6-(time.time()-last.get(host,0))
    if w>0: time.sleep(w)
    req=urllib.request.Request(u,headers={'User-Agent':UA,'Accept-Encoding':'gzip, deflate','Accept':'text/html,application/xml;q=0.9,*/*;q=0.8'})
    st=None; body=b''; final=u; err=None
    try:
        with urllib.request.urlopen(req,timeout=60) as r:
            st=r.status; final=r.geturl(); body=r.read(); enc=r.headers.get('Content-Encoding','')
    except urllib.error.HTTPError as e:
        st=e.code; body=e.read(); enc=e.headers.get('Content-Encoding','')
    except Exception as e:
        err=repr(e); enc=''
    last[host]=time.time()
    try:
        if enc=='gzip': body=gzip.decompress(body)
        elif enc=='deflate': body=zlib.decompress(body)
    except Exception as e: err=repr(e)
    open(f'{D}/raw/http/{h}.body','wb').write(body)
    json.dump({'url':u,'final':final,'status':st,'err':err,'bytes':len(body),'t':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())},open(mp,'w'))
    print(st,len(body),u,flush=True)
