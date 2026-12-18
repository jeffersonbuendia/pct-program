import json, re, csv, copy, shutil, zipfile, os, datetime
from docx import Document
from docx.oxml.ns import qn
V8='/home/claude/pct-program/ms4/v8'
old=json.load(open(V8+'/code/specs_cop_orig.json')); new=json.load(open(V8+'/code/specs_usd.json'))
FX='Costs in thousand 2026 US dollars (COP 3,468.37 per US$).'
LOG=[]
num=lambda s: re.findall(r'−?\d[\d,]*\.?\d*', s)
def setcell(cell,txt):
    p=cell.paragraphs[0]
    if p.runs:
        p.runs[0].text=txt
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
    else: p.add_run(txt)
def setpar(p,txt):
    if p.runs:
        p.runs[0].text=txt
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
    else: p.add_run(txt)
def log(doc,tid,where,o,n,unit):
    on,nn=num(o),num(n)
    if len(on)==len(nn) and len(on)>1 and not re.search(r'[a-zA-Z]{3}',re.sub(r'(COP|USD|million|thousand|per|day|US|PSA)','',o)) :
        for a,b in zip(on,nn): LOG.append([doc,tid,where,a,b,unit])
    else: LOG.append([doc,tid,where,o,n,unit])
def delcol(tbl,j):
    t=tbl._tbl
    grid=t.find(qn('w:tblGrid')); gc=grid.findall(qn('w:gridCol'))
    for tr in t.findall(qn('w:tr')):
        tcs=tr.findall(qn('w:tc'))
        if len(tcs)==len(gc): tr.remove(tcs[j])
        else:  # merged group row
            sp=tcs[1].find(qn('w:tcPr')).find(qn('w:gridSpan')); sp.set(qn('w:val'),str(int(sp.get(qn('w:val')))-1))
    tot=sum(int(g.get(qn('w:w'))) for g in gc); grid.remove(gc[j]); return tot
def rewidth(tbl,widths,tot):
    t=tbl._tbl; gc=t.find(qn('w:tblGrid')).findall(qn('w:gridCol'))
    ws=[int(tot*w) for w in widths]
    for g,w in zip(gc,ws): g.set(qn('w:w'),str(w))
    for tr in t.findall(qn('w:tr')):
        tcs=tr.findall(qn('w:tc'))
        if len(tcs)==len(gc):
            for tc,w in zip(tcs,ws):
                pr=tc.find(qn('w:tcPr')); x=pr.find(qn('w:tcW')); x.set(qn('w:w'),str(w)); x.set(qn('w:type'),'dxa')
def tables(doc,name,specs,docs_tables):
    for so,sn,tb in zip(specs[0],specs[1],docs_tables):
        tid=so['id']+(' '+so['panel'].split('.')[0] if so.get('panel') else '')
        nrow=len(so['rows']); rows=tb.rows
        if len(so['header'])!=len(sn['header']):
            j=[i for i,h in enumerate(so['header']) if 'COP' in h]
            j=j[0]
            for r,(ro,rn) in enumerate(zip(so['rows'],sn['rows'])):
                LOG.append([name,tid,f"{ro[0][:50]} | {so['header'][j]}",ro[j],rn[-1] if so['id']!='Table S7' else ro[j],'column removed; USD value in retained column' if so['id']!='Table S7' else 'column removed (USD price column retained)'])
            tot=delcol(tb,j); rewidth(tb,sn['widths'],tot)
        rows=tb.rows
        hdr=rows[-nrow-1]; body=rows[-nrow:]
        for c,(a,b) in enumerate(zip(so['header'] if len(so['header'])==len(sn['header']) else sn['header'],sn['header'])):
            cell=hdr.cells[c]
            if cell.text.strip()!=b.strip(): setcell(cell,b)
        if len(so['header'])==len(sn['header']):
            for c,(a,b) in enumerate(zip(so['header'],sn['header'])):
                if a!=b: LOG.append([name,tid,'column header',a,b,'header relabeled (no value)'])
        for r,(row,rn,ro) in enumerate(zip(body,sn['rows'],so['rows'])):
            for c,b in enumerate(rn):
                cell=row.cells[c]
                if cell.text.strip()!=b.strip():
                    o=cell.text; setcell(cell,b)
                    if len(so['header'])==len(sn['header']):
                        unit='thousand 2026 USD' if 'thousand 2026 USD' in sn['header'][c] else ('2026 USD' if 'USD' in b or 'USD' in sn['header'][c] else 'see cell')
                        if 'avoided, median' in sn['header'][c] and 'per USD 288.3' in sn['header'][c]: unit='deaths per USD 288.3 thousand'
                        log(name,tid,f"{ro[0][:50]} | {so['header'][c][:60]}",o,b,unit)
def repl(par,a,b):
    t=par.text
    assert a in t,(a,t[:80])
    setpar(par,t.replace(a,b))
def paras(doc,name,specs):
    P=doc.paragraphs; unmatched=[]
    for so,sn in zip(*specs):
        tid=so['id']+(' '+so['panel'].split('.')[0] if so.get('panel') else '')
        for k in ('note','panel'):
            if so.get(k) and so[k]!=sn[k]:
                m=[p for p in P if p.text.strip()==so[k].strip()]
                if m:
                    o=m[0].text; setpar(m[0],sn[k])
                    o2=o.replace('(COP 3,468.37 per US$)',''); n2=sn[k].replace(FX,'').replace('(COP 3,468.37 per US$)','')
                    ro=re.findall(r'COP [\d,\.]+(?: million)?|\(COP\)|, COP\b|2026 COP',o2); rn=re.findall(r'USD [\d,\.]+(?: thousand)?',n2)
                    if k=='note':
                        ro=[x for x in re.findall(r'COP [\d,\.]+(?: million)?',o2)]
                        old_new=list(zip(ro,[x for x in rn if x not in o2]))
                        for a,b in old_new: LOG.append([name,tid,'note text',a,b,'thousand 2026 USD' if 'thousand' in b else '2026 USD'])
                        if not old_new: LOG.append([name,tid,'note text','(no value; unit wording only)','',''])
                else: unmatched.append((tid,k,so[k][:70]))
    return unmatched
def addfx(doc,names):
    for p in doc.paragraphs:
        if p.text.startswith(names) and FX not in p.text:
            setpar(p,p.text.rstrip()+' '+FX); LOG.append([DN,p.text[:12],'caption note','(none)',FX,'exchange-rate note added'])
import sys
def run(fn,sl,out,figs,DNAME):
    global DN; DN=DNAME
    d=Document(V8+'/'+fn); specs=(old[sl],new[sl])
    tables(DNAME,DNAME,specs,d.tables)
    print(DNAME,'unmatched',paras(d,DNAME,specs))
    return d
tf=run('tf_v7.docx',slice(0,5),None,None,'TF')
for p in tf.paragraphs:
    if p.text.startswith('Table 3.') and 'COP 1,000 million' in p.text:
        setpar(p,p.text.replace('per COP 1,000 million avoided','per USD 288.3 thousand avoided')); LOG.append(['TF','Table 3','table caption','COP 1,000 million','USD 288.3 thousand','ratio denominator (1,000 million COP = USD 288.3 thousand)'])
# figure captions
for p in tf.paragraphs:
    if re.match(r'Figure [123]\.',p.text): setpar(p,p.text.rstrip()+' '+FX); LOG.append(['TF',p.text[:8],'figure caption','(none)',FX,'exchange-rate note added; axes relabeled'])
su=run('supp_v7.docx',slice(5,None),None,None,'SUPP')
for p in su.paragraphs:
    if p.text.startswith('Figure S2.'): setpar(p,p.text.rstrip()+' '+FX); LOG.append(['SUPP','Figure S2','figure caption','(none)',FX,'exchange-rate note added; axes relabeled'])
# Table 2 note etc. already handled via spec; S4 params note ok
# paragraph/panel labels not in spec: none
for d,name in ((tf,'TF'),(su,'SUPP')):
    cp=d.core_properties; cp.author='Jefferson Antonio Buendía Rodríguez'; cp.last_modified_by='Jefferson Antonio Buendía Rodríguez'
    cp.title=''; cp.comments=''; cp.modified=datetime.datetime.utcnow()
out=V8+'/out'; os.makedirs(out,exist_ok=True)
tf.save('/tmp/tf_tmp.docx'); su.save('/tmp/su_tmp.docx')
# swap images (same order as media files)
def swapimgs(src,dst,imgs):
    zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data=zin.read(it.filename)
        if it.filename.startswith('word/media/'):
            data=open(imgs[it.filename.split('/')[-1]],'rb').read()
        zout.writestr(it,data)
    zout.close()
F=V8+'/code/figuras/'
swapimgs('/tmp/tf_tmp.docx',out+'/TF_v8_USD.docx',{'image1.png':F+'Figure1_consequences_3y.png','image2.png':F+'Figure2_annual.png','image3.png':F+'Figure3_tornado_price.png'})
swapimgs('/tmp/su_tmp.docx',out+'/SUPP_v8_USD.docx',{'image1.png':F+'FigureS1_model_diagram.png','image2.png':F+'FigureS2_accuracy_sets.png'})
with open(V8+'/conversion_log.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['documento','tabla_o_figura','celda_o_panel','valor_COP_original','valor_USD_nuevo','unidad_nueva']); w.writerows(LOG)
print(len(LOG))
