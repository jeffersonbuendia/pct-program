import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
BLUE='#1f5a8a'; ORANGE='#d9822b'; GREY='#6b6b6b'; GREEN='#3a7d44'; LG='#e6e6e6'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':18,'axes.labelsize':20,'xtick.labelsize':18,'ytick.labelsize':18,
 'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':200,'savefig.dpi':200})
OUT='/home/claude/pct-program/deck/figuras/'
def fig(): return plt.figure(figsize=(13.33,7.5))
def es(x,d=0):
    s=f'{x:,.{d}f}'; return s.replace(',',' ').replace('.',',') if d==0 else s.replace(',','X').replace('.',',').replace('X',' ')
def esf(d): return mt.FuncFormatter(lambda v,_: es(v,d))
