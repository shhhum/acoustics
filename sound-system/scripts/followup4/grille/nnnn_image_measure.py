import sys
from PIL import Image
import numpy as np
for fn,box,wmm,wpx in [("Trent25_front_flat-768x769.png",(330,370,660,720),800,None),("Devor30_front_flat-768x769.png",(300,400,470,520),800,None),("Devor30_front_flat-768x769.png",(150,520,270,720),800,None)]:
    im=Image.open(fn).convert("RGBA"); a=np.asarray(im).astype(float)
    alpha=a[:,:,3]; cols=np.where(alpha.max(axis=0)>128)[0]; print(fn,"body px width",cols.min(),cols.max(), "mm/px",wmm/(cols.max()-cols.min()+1))
    g=a[:,:,:3].mean(axis=2)[box[1]:box[3],box[0]:box[2]]
    print(" crop lum pctiles",np.percentile(g,[5,25,50,75,95]).round(1))
    # row profile through middle
    for r in (g.shape[0]//2, g.shape[0]//2+10):
        print(" row",r," ".join(f"{int(v):d}" for v in g[r,:120]))
