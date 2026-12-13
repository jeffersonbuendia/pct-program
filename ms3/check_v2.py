import importlib.util,sys,re
sys.path.insert(0,'/home/claude/ms')
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
import build
S=load('/home/claude/pct-program/ms3/ms3_en_sections_v2.py','s').S; R=load('/home/claude/pct-program/ms3/refs_ms3_en_v2.py','r').R
out,rl,order=build.build(S,R)
print('refs',len(order),'unused new:',[k for k in R if k not in order and k in ('stockmann','shaikh','weiss','vandebeek','bradley','harris','aaputi','kirolos','borland','alejandre','quinonez','tchou','mullan','schwartz14','chua16','chua20','dorney','bakkum')])
seen=0;bad=0
for _,md in out:
    for m in re.finditer(r'\((\d{1,2}(?:[,–]\d{1,2})*)\)',md):
        for part in m.group(1).split(','):
            a=int(part.split('–')[0])
            if a>seen+1: print('ORDER PROBLEM',a,seen); bad+=1
            seen=max(seen,int(part.split('–')[-1]))
print('order problems',bad)
for k,md in out:
    if k in('intro','discussion'): print(k,len(re.sub(r'[#*]','',md).split()),'words')
