import re, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE
from pptx.oxml.ns import qn
from lxml import etree
BLUE='3333B2'; DARK='1A1A1A'; GRAYT='555555'; OR='B5532A'; GR='3A8047'; GY='8A96A3'; LG='C3C9D2'; YEL='D9B52E'; FOOT='24246B'
FONT='Calibri'
def rgb(h): return RGBColor.from_string(h)
def es(x,d=0):
    return f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
def runs(p,text,size,color=DARK,bold=False,font=FONT):
    parts=re.split(r'(\*\*.*?\*\*)',text)
    for part in parts:
        if not part: continue
        b=part.startswith('**')
        r=p.add_run(); r.text=part[2:-2] if b else part
        r.font.size=Pt(size); r.font.name=font
        r.font.bold=True if (b or bold) else False
        r.font.color.rgb=rgb(BLUE if b else color)
def tb(sl,x,y,w,h,text,size=14,bold=False,color=DARK,align='l',anchor='m',italic=False,fill=None):
    s=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=s.text_frame; tf.word_wrap=True
    if fill: s.fill.solid(); s.fill.fore_color.rgb=rgb(fill)
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    tf.vertical_anchor={'m':MSO_ANCHOR.MIDDLE,'t':MSO_ANCHOR.TOP,'b':MSO_ANCHOR.BOTTOM}[anchor]
    for i,line in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment={'l':PP_ALIGN.LEFT,'c':PP_ALIGN.CENTER,'r':PP_ALIGN.RIGHT}[align]
        runs(p,line,size,color,bold)
        if italic:
            for r in p.runs: r.font.italic=True
    return s
def line(sl,x1,y1,x2,y2,color=DARK,w=1.5,dash=False,arrow=False):
    c=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x1),Inches(y1),Inches(x2),Inches(y2))
    c.line.color.rgb=rgb(color); c.line.width=Pt(w)
    if dash: c.line.dash_style=MSO_LINE.DASH
    if arrow:
        ln=c.line._get_or_add_ln(); t=etree.SubElement(ln,qn('a:tailEnd')); t.set('type','triangle')
    return c
def rect(sl,x,y,w,h,fill=None,outline=None,ow=1.25,shape=MSO_SHAPE.RECTANGLE):
    s=sl.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    s.shadow.inherit=False
    if fill: s.fill.solid(); s.fill.fore_color.rgb=rgb(fill)
    else: s.fill.background()
    if outline: s.line.color.rgb=rgb(outline); s.line.width=Pt(ow)
    else: s.line.fill.background()
    return s
def box(sl,x,y,w,h,text,size=14,fill=None,outline=None,color=DARK,bold=False,ow=1.25):
    s=rect(sl,x,y,w,h,fill,outline,ow); tf=s.text_frame; tf.word_wrap=True
    tf.margin_left=tf.margin_right=Inches(0.05); tf.margin_top=tf.margin_bottom=Inches(0.02); tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    for i,l in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment=PP_ALIGN.CENTER; runs(p,l,size,color,bold)
    return s
def dot(sl,cx,cy,d,color):
    return rect(sl,cx-d/2,cy-d/2,d,d,fill=color,shape=MSO_SHAPE.OVAL)
def source(sl,text):
    tb(sl,0.45,6.62,12.4,0.42,text,11,color=GRAYT,anchor='t')
def caption(sl,text,y=6.05,size=20):
    tb(sl,0.45,y,12.4,0.55,text,size,anchor='m')
def set_title(sl,text):
    t=sl.shapes.title; t.text_frame.text=''
    p=t.text_frame.paragraphs[0]; r=p.add_run(); r.text=text
    r.font.size=Pt(28 if len(text)<=62 else (26 if len(text)<=85 else 23)); r.font.bold=True; r.font.name=FONT; r.font.color.rgb=rgb('FFFFFF')
def bullets(sl,items,x=0.6,y=1.5,w=12.1,s1=26,s2=21,gap=22):
    s=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(5.0)); tf=s.text_frame; tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    first=True
    for it in items:
        l1,l2=(it,[]) if isinstance(it,str) else it
        p=tf.paragraphs[0] if first else tf.add_paragraph(); first=False
        runs(p,l1,s1); pPr=p._p.get_or_add_pPr(); pPr.set('marL','342900'); pPr.set('indent','-342900')
        p.space_before=Pt(gap)
        for tag,attrs in (('a:buClr',None),):
            c=etree.SubElement(pPr,qn('a:buClr')); e=etree.SubElement(c,qn('a:srgbClr')); e.set('val',BLUE)
        bs=etree.SubElement(pPr,qn('a:buSzPct')); bs.set('val','80000')
        bf=etree.SubElement(pPr,qn('a:buFont')); bf.set('typeface','Arial')
        bc=etree.SubElement(pPr,qn('a:buChar')); bc.set('char','▪')
        for t in l2:
            q=tf.add_paragraph(); runs(q,t,s2,'333333'); q.space_before=Pt(8)
            qp=q._p.get_or_add_pPr(); qp.set('marL','742950'); qp.set('indent','0'); etree.SubElement(qp,qn('a:buNone'))
    return s
def cell_fmt(c,text,size,bold=False,color=DARK,fill=None,align='l',top=False):
    c.text=''; tf=c.text_frame; tf.word_wrap=True
    for i,l in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment={'l':PP_ALIGN.LEFT,'c':PP_ALIGN.CENTER}[align]; runs(p,l,size,color,bold)
    c.vertical_anchor=MSO_ANCHOR.MIDDLE
    c.margin_left=c.margin_right=Inches(0.08); c.margin_top=c.margin_bottom=Inches(0.04)
    if fill: c.fill.solid(); c.fill.fore_color.rgb=rgb(fill)
    else: c.fill.background()
    tcPr=c._tc.get_or_add_tcPr()
    for tag in ('a:lnL','a:lnR','a:lnT','a:lnB'):
        ln=etree.SubElement(tcPr,qn(tag)); ln.set('w','9525' if tag=='a:lnB' else '0')
        if tag=='a:lnB':
            sf=etree.SubElement(ln,qn('a:solidFill')); cl=etree.SubElement(sf,qn('a:srgbClr')); cl.set('val','9AA0B5')
        else: etree.SubElement(ln,qn('a:noFill'))
    # fill must precede borders? reorder: move fill elements first
    for f in tcPr.findall(qn('a:solidFill'))+tcPr.findall(qn('a:noFill')):
        tcPr.remove(f); tcPr.append(f)
def table(sl,x,y,w,colw,rows,size=18,rowh=0.55,aligns=None,hl_rows=()):
    n=len(rows); m=len(rows[0])
    gs=sl.shapes.add_table(n,m,Inches(x),Inches(y),Inches(w),Inches(rowh*n)); t=gs.table
    tblPr=t._tbl.tblPr; 
    for a in ('firstRow','bandRow'): tblPr.set(a,'0')
    sid=tblPr.find(qn('a:tableStyleId'))
    if sid is not None: sid.text='{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
    tot=sum(colw)
    for j,cw in enumerate(colw): t.columns[j].width=Inches(w*cw/tot)
    for i,r in enumerate(rows):
        t.rows[i].height=Inches(rowh)
        for j,v in enumerate(r):
            al=(aligns[j] if aligns else 'l')
            if i==0: cell_fmt(t.cell(i,j),v,size,True,'FFFFFF',BLUE,'c' if j>0 else 'l')
            else: cell_fmt(t.cell(i,j),v,size,(i in hl_rows),BLUE if i in hl_rows else DARK,None,al)
    return gs
