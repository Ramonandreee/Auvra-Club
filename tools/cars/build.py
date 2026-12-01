import numpy as np,json,sys
from PIL import Image
from scipy import ndimage
up='/root/.claude/uploads/33665eb5-dcb9-5ac7-b4ee-9e7d8f68573b/'
F=['eca804e5','c6ff0b90','d6700c88','94bd2243','62a80d0d','a430745e'];CLR=[0.19,0.17,0.24,0.12,0.10,0.17];BELT=[0,0.98,0,0,0,0.92]
P=json.load(open(sys.argv[1]));DBGR=[];OUTD=sys.argv[2];DATA=[]
def mk(im,thr=40):
  d=np.abs(im-255).max(2);m=d>thr;m=ndimage.binary_opening(m,iterations=1);m=ndimage.binary_closing(m,iterations=3);return ndimage.binary_fill_holes(m)
def resamp(a,N):
  x=np.linspace(0,len(a)-1,N);return np.interp(x,np.arange(len(a)),a)
for k,f in enumerate(F):
  p=P[str(k)];img=Image.open(up+f+'-image.png').convert('RGB');im=np.array(img).astype(np.float32);m=mk(im,14 if k==4 else 40);
  if k==4:m=ndimage.binary_fill_holes(ndimage.binary_closing(m,iterations=8))
  IW=im.shape[1]
  L=p['L'];x0,y0,x1,y1=p['side'];n=x1-x0;s=L/n
  (fx,cy,R),(rx,_,_)=p['wheels'];gy=y0+cy+R          # linha do chão (px absoluto)
  # topo: o trecho de máscara contínuo que contém a linha do meio da carroceria (exclui aerofólio solto e antena)
  ymid=int(gy-0.45/s);top=np.zeros(n)
  for i in range(n):
    col=m[y0:int(gy)+1,x0+i];yy=min(ymid-y0,len(col)-1)
    if not col[yy]:
      idx=np.where(col)[0];top[i]=np.nan if len(idx)==0 else (idx[np.argmin(np.abs(idx-yy))])
      if np.isnan(top[i]):continue
      yy=int(top[i])
    while yy>0 and col[yy-1]:yy-=1
    top[i]=yy
  ok=~np.isnan(top);top=np.interp(np.arange(n),np.where(ok)[0],top[ok]);top=ndimage.median_filter(top,size=max(7,n//50))
  roofH=(gy-(y0+top))*s
  # vista de cima: meia-largura por linha (nariz em cima), sem retrovisores
  tx0,ty0,tx1,ty1=p['top'];T=m[ty0:ty1,tx0:tx1];tl=ty1-ty0;st=L/tl
  hw=np.array([(np.where(r)[0][-1]-np.where(r)[0][0])/2 if r.any() else 0 for r in T],float);hw=ndimage.median_filter(hw,size=max(9,tl//9))*st
  tcx=np.array([(np.where(r)[0][-1]+np.where(r)[0][0])/2 if r.any() else (tx1-tx0)/2 for r in T]);tcx=float(np.median(tcx))+tx0
  Wm=float(hw.max())
  # frente / traseira: meia-largura (fração da largura máxima) por altura
  def endprof(b):
    ex0,ey0,ex1,ey1=b;E_=m[ey0:ey1,ex0:ex1];rows=[(np.where(r)[0][-1]-np.where(r)[0][0])/2 if r.any() else 0 for r in E_];rows=np.array(rows,float)
    cx=float(np.median([(np.where(r)[0][-1]+np.where(r)[0][0])/2 for r in E_ if r.any()]))+ex0
    rows=ndimage.median_filter(rows,size=max(9,(ey1-ey0)//7));body=np.percentile(rows,90);frac=np.clip(rows/body,0,1)
    return frac[::-1],cx,body,ey0,ey1   # de baixo para cima
  ff,fcx,fbody,fy0,fy1=endprof(p['front']);rf,rcx,rbody,ry0,ry1=endprof(p['rear'])
  DBGR.append([x0,y0,gy,(y0+top).tolist(),s]);N=96;roof=resamp(roofH,N);hwN=resamp(hw,N);M=40;ffN=resamp(ff,M);rfN=resamp(rf,M)
  Hmax=float(roofH.max())
  wheels=[[float(fx/n),float(R*s)],[float(rx/n),float(R*s)]]
  _lb=ndimage.uniform_filter(im[y0:int(gy),x0:x1].mean(2),9);_yy,_xx=np.unravel_index(np.argmin(_lb),_lb.shape);DK=[int(x0+_xx),int(y0+_yy)]
  DATA.append(dict(L=L,Hm=round(Hmax,3),W=round(Wm,3),clr=CLR[k],roof=[round(v,3) for v in roof],hw=[round(v,3) for v in hwN],ff=[round(v,3) for v in ffN],rf=[round(v,3) for v in rfN],wh=[[round(a,4),round(b,3)] for a,b in wheels],rim=round(p['rim']*s,3),
    side=[x0,y0,x1,round(gy,1)],top=[round(tcx,1),ty0,ty1,round(Wm/st,1)],front=[round(fcx,1),fy0,fy1,round(fbody,1)],rear=[round(rcx,1),ry0,ry1,round(rbody,1)],dark=DK,S=IW))
  # textura RGBA: alfa = 255 pintura, 128 luzes, 0 resto
  hsv=np.array(img.convert('HSV')).astype(np.float32);sat=hsv[...,1]/255;lum=im.mean(2)/255
  door=im[int(gy-0.9/s):int(gy-0.7/s),x0+int(0.45*n):x0+int(0.55*n)].reshape(-1,3);dc=np.median(door,0);dl=dc.mean()/255
  A=np.zeros(lum.shape,np.uint8)
  Hh,Ww=lum.shape;YY,XX=np.mgrid[0:Hh,0:Ww]
  if k in (0,2):paint=(sat<0.16)&(np.abs(lum-dl)<(0.22 if k==0 else 0.1))
  elif k==3:paint=(im[...,0]>im[...,1]*1.6)&(im[...,0]>im[...,2]*1.6)&(sat>0.4)
  elif k==4:paint=(lum>0.74)&(sat<0.12)
  else:
    belt=gy-BELT[k]/s;paint=(lum<0.6)&(sat<0.3)&(XX>=x0)&(XX<x1)&(YY>belt)&(YY<y1+40)
    for (bb,fr) in ((p['front'],0.6),(p['rear'],0.6)):ex0,ey0,ex1,ey1=bb;paint|=(lum<0.6)&(sat<0.3)&(XX>=ex0)&(XX<ex1)&(YY>ey0+(ey1-ey0)*(1-fr))&(YY<ey1)
    paint|=(lum<0.6)&(sat<0.3)&(XX>=tx0)&(XX<tx1)&(((YY>=ty0)&(YY<ty0+0.27*tl))|((YY>ty0+0.8*tl)&(YY<ty1)))
  for (wx,wy,wr) in p['wheels']:paint&=~(((XX-(x0+wx))**2+(YY-(y0+wy))**2)<(wr*1.08)**2)
  paint&=m;paint=ndimage.binary_opening(paint,iterations=1);A[paint]=255
  lin=(im/255)**2.2;LUM=(lin@np.array([0.299,0.587,0.114]));lref=float(np.median(LUM[paint])) if paint.any() else 0.3
  if k in (1,5):lref=0.03
  red=(im[...,0]>130)&(im[...,0]>im[...,1]*2.0)&(im[...,0]>im[...,2]*2.0)
  if k!=3:A[red&m]=128
  fx0=int(fcx-fbody);fx1=int(fcx+fbody);FH=fy1-fy0
  hl=np.zeros_like(A,bool);hl[fy0+int(FH*0.3):fy0+int(FH*0.62),fx0:fx1]=True;cxm=np.abs(np.arange(im.shape[1])-fcx)>fbody*0.45
  A[hl&cxm[None,:]&(lum>(0.985 if k==4 else 0.82))&m]=128
  DATA[-1]['lref']=round(lref,4)
  rgb=Image.fromarray(im.astype(np.uint8),'RGB').resize((1024,1024),Image.LANCZOS);al=Image.fromarray(A,'L').resize((1024,1024),Image.NEAREST);rgb.putalpha(al);rgb.save(OUTD+'/car%d.webp'%k,quality=85,method=6,alpha_quality=100,exact=True)
  print(k,'H',round(Hmax,2),'W',round(Wm*2,2),'R',round(R*s,3),'eixo',round((rx-fx)*s,2),'pint',int((A==255).sum()),'luz',int((A==128).sum()))
json.dump(DBG,open(OUTD+'/../../../../dbg_roof.json','w')) if False else None
json.dump(DATA,open(OUTD+'/cars.json','w'),separators=(',',':'))

from PIL import ImageDraw
for k,f in enumerate(F):
  x0,y0,gy,tp,s=DBGR[k];img=Image.open(up+f+'-image.png').convert('RGB');d=ImageDraw.Draw(img)
  for i in range(0,len(tp),2):d.point((x0+i,tp[i]),fill=(255,0,255));d.point((x0+i,tp[i]+1),fill=(255,0,255))
  d.line([x0,gy,x0+len(tp),gy],fill=(0,200,255),width=2);d.line([x0,gy-DATA[k]['clr']/s,x0+len(tp),gy-DATA[k]['clr']/s],fill=(0,255,0),width=1)
  img.crop((x0,y0-10,x0+len(tp),int(gy)+15)).resize(((len(tp))//2,(int(gy)+25-y0)//2)).save(sys.argv[3]+'/r%d.png'%k)
