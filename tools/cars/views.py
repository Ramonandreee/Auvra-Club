import numpy as np,sys,json
from PIL import Image
from scipy import ndimage
up='/root/.claude/uploads/33665eb5-dcb9-5ac7-b4ee-9e7d8f68573b/'
F=['eca804e5','c6ff0b90','d6700c88','94bd2243','62a80d0d','a430745e']
out={}
for k,f in enumerate(F):
  im=np.array(Image.open(up+f+'-image.png').convert('RGB')).astype(np.float32)
  H,W,_=im.shape
  d=np.abs(im-255).max(2)            # distância do branco
  m=d>28
  m=ndimage.binary_closing(m,iterations=6);m=ndimage.binary_fill_holes(m)
  lab,n=ndimage.label(m);objs=ndimage.find_objects(lab)
  boxes=[]
  for i,s in enumerate(objs):
    a=(lab[s]==i+1).sum()
    if a<3000:continue
    boxes.append([s[1].start,s[0].start,s[1].stop,s[0].stop,int(a)])
  boxes.sort(key=lambda b:-b[4])
  print(k,W,H,[b for b in boxes[:6]])
  out[k]=boxes[:6]
json.dump(out,open(sys.argv[1],'w'))
