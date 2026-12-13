import os,subprocess,tempfile
from f5a import *
from PIL import Image
tmp=tempfile.mkdtemp(); seq=[]  # (path,dur)
def save(fg,name):
    p=os.path.join(tmp,name); fg.savefig(p,dpi=96); plt.close(fg); return p
p=save(frame(1),"s1.png"); seq.append((p,4.0))
for s in range(2,6):
    for i,r in enumerate([k/12 for k in range(1,13)]):
        # easing
        seq.append((save(frame(s,r),f"s{s}_{i}.png"),0.1))
    seq.append((save(frame(s,1.0),f"s{s}_hold.png"),3.8))
tot=sum(d for _,d in seq); print("duracion s",tot)
# GIF
ims=[Image.open(p).convert("RGB").quantize(colors=64,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE) for p,_ in seq]
ims[0].save(OUT+"F5A_animacion.gif",save_all=True,append_images=ims[1:],duration=[int(d*1000) for _,d in seq],loop=0,optimize=False)
# MP4 por concat
lst=os.path.join(tmp,"l.txt")
with open(lst,"w") as fh:
    for p,d in seq: fh.write(f"file '{p}'\nduration {d}\n")
    fh.write(f"file '{seq[-1][0]}'\n")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-vf","fps=10,format=yuv420p,scale=1280:720","-c:v","libx264","-crf","20","-an",OUT+"F5A_animacion.mp4"],check=True)
