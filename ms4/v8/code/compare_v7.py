import json,sys
from docx import Document
spec=json.load(open(sys.argv[1]))
tf=Document('tf_v7.docx').tables; sp=Document('supp_v7.docx').tables
docs=tf+sp
assert len(docs)==len(spec)
tot=0;bad=0
for s,t in zip(spec,docs):
    rows=[[c.text for c in r.cells] for r in t.rows]
    n=len(s['rows']); body=rows[-n:]; hdr=rows[-n-1]
    hb=sum(1 for a,b in zip(hdr,s['header']) if a.strip()!=b.strip())
    if hb: print('HDR diff',s['id'],s.get('panel','')[:20],[(a,b) for a,b in zip(hdr,s['header']) if a.strip()!=b.strip()][:3])
    for i,(r,sr) in enumerate(zip(body,s['rows'])):
        for j,(a,b) in enumerate(zip(r,sr)):
            tot+=1
            if a.strip()!=b.strip(): bad+=1; print('DIFF',s['id'],(s.get('panel') or '')[:12],i,j,repr(a[:70]),'|',repr(b[:70]))
print(tot,bad)
