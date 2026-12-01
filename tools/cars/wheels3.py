import numpy as np,json,cv2,sys
from PIL import Image,ImageDraw
up='/root/.claude/uploads/33665eb5-dcb9-5ac7-b4ee-9e7d8f68573b/'
F=['eca804e5','c6ff0b90','d6700c88','94bd2243','62a80d0d','a430745e']
P=json.load(open(sys.argv[1]));SP=sys.argv[2]
for k,f in enumerate(F):
  p=P[str(k)];x0,y0,x1,y1=p['side'];img=cv2.imread(up+f+'-image.png');crop=img[y0:y1,x0:x1];g=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY);g=cv2.GaussianBlur(g,(5,5),0)
  E=cv2.Canny(g,40,110).astype(np.float32)/255;E=cv2.dilate(E,np.ones((3,3)));h,n=E.shape
  A=np.linspace(0,2*np.pi,90,endpoint=False);best=(-1,)
  for r in range(int(n*0.035),int(n*0.13)+1,2):
    for cy in range(int(h*0.45),h-int(r*0.85),2):
      dx=np.round(r*np.cos(A)).astype(int);dy=np.round(r*np.sin(A)).astype(int);ok=(cy+dy>=0)&(cy+dy<h)
      sc=np.zeros(n)
      for a,b in zip(dx[ok],dy[ok]):
        row=E[cy+b];sh=np.zeros(n);
        if a>=0:sh[:n-a]=row[a:]
        else:sh[-a:]=row[:n+a]
        sc+=sh
      sc/=ok.sum()
      a0=max(r,int(n*0.08));b1=min(n-r,int(n*0.95));fr=int(np.argmax(sc[a0:int(n*0.45)]))+a0;re=int(np.argmax(sc[int(n*0.55):b1]))+int(n*0.55)
      t=sc[fr]+sc[re]
      if t>best[0]:best=(t,r,cy,fr,re)
  t,r,cy,fr,re=best
  L=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY).astype(float);R=[]
  for cx in (fr,re):
    col=L[:,cx-3:cx+4].mean(1);y=cy+int(r*1.06)
    while y<h-1 and col[y]>=75:y+=1
    while y<h-1 and col[y]<75:y+=1
    R.append(y-cy)
  rt=float(np.median(R));p['wheels']=[[fr,cy,rt],[re,cy,rt]];p['rim']=r;print(k,best,'pneu',R)
  im=Image.open(up+f+'-image.png').convert('RGB').crop((x0,y0,x1,y1));d=ImageDraw.Draw(im)
  for cx,cy_,rr in p['wheels']:
    d.ellipse([cx-rr,cy_-rr,cx+rr,cy_+rr],outline=(0,255,0),width=4);rr=p['rim'];d.ellipse([cx-rr,cy_-rr,cx+rr,cy_+rr],outline=(255,0,255),width=3)
  im.resize((n//2,h//2)).save(SP+'/w%d.png'%k)
json.dump(P,open(sys.argv[1],'w'))
