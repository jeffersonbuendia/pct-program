import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"Carlito","font.size":18,"axes.unicode_minus":False,
  "axes.spines.top":False,"axes.spines.right":False})
BLUE="#1f5a8a"; ORANGE="#d9822b"; GRAY="#6b6b6b"; GREEN="#3a7d44"; LGRAY="#d3d3d3"; INK="#222222"
OUT="/home/claude/pct-program/deck/figuras/"
CSV="/home/claude/ms/code/ms1_outputs/"
def rows():
    d={}
    for r in csv.DictReader(open(CSV+"table2_pooled_accuracy.csv")):
        d[r["analysis"]]=r
    return d
def f(x,nd=1):
    return f"{float(x):.{nd}f}".replace(".",",")
def n_fmt(n):
    return f"{int(n):,}".replace(","," ")  # espacio fino
def new_fig():
    return plt.figure(figsize=(13.333,7.5),dpi=200,facecolor="white")
