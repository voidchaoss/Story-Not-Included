"""The real-photo thumbnail, 1920x1080: python make/thumbnail.py. Cutouts of the film, reference fonts."""
import os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; R=P+"assets/cut/"; F=P+"../../.claude/skills/video-production-workflow/assets/fonts/"; O=P
W,H=1920,1080; CREAM,INK,RED=(246,236,217),(16,19,26),(220,47,28); rng=np.random.default_rng(4)
def cut(n,h,rot=0,tint=True):
    i=Image.open(R+n+".webp").convert("RGBA"); i=i.resize((round(i.width*h/i.height),h),Image.LANCZOS)
    if tint:
        a=np.asarray(i).astype("f4"); g=a[...,:3]@[.3,.59,.11]; g=np.clip((g-128)*1.14+134,0,255); a[...,:3]=np.clip(g[...,None]*[.99,1,.955],0,255); i=Image.fromarray(a.astype("u1"))
    return i.rotate(rot,Image.BICUBIC,expand=True)
def shadow(C,i,x,y,dx=22,dy=26,b=26,o=.6):
    s=Image.new("RGBA",C.size); m=i.getchannel("A").point(lambda v:int(v*o)); s.paste((4,10,8,255),(x+dx,y+dy),m); C.alpha_composite(s.filter(ImageFilter.GaussianBlur(b))); C.alpha_composite(i,(x,y)) if x>=0 and y>=0 else C.paste(i,(x,y),i)
def back(n,box,dark=1.):
    i=Image.open(R+n+".webp").convert("RGBA").crop(box).convert("L").resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)); g=np.asarray(i).astype("f4")/255; g=np.clip((g-.08)*1.05,0,1)[...,None]
    c=np.array([10,26,20])*(1-g)+np.array([122,160,132])*g; y,x=np.mgrid[0:H,0:W]; v=1-.62*np.clip(np.hypot((x-W*.56)/W,(y-H*.42)/H)*1.35-.18,0,1); return Image.fromarray(np.clip(c*v[...,None]*dark,0,255).astype("u1")).convert("RGBA")
def text(s,font,size,col,sp=0):
    f=ImageFont.truetype(F+font,size); x=60; I=Image.new("RGBA",(int(sum(f.getlength(c)+sp for c in s))+140,int(size*1.6)+60)); d=ImageDraw.Draw(I)
    for k,c in enumerate(s): d.text((60+f.getlength(s[:k])+sp*k,40),c,font=f,fill=col+(255,))
    return I.crop(I.getbbox())
def label(s,size,col,bg,rot):
    t=text(s,"Anton-Regular.ttf",size,col,1); w,h=t.width+70,t.height+52; n=lambda k:rng.normal(0,3.2,k).cumsum()*.35; P=[(x,8+v) for x,v in zip(range(0,w+1,12),n(w//12+1))]+[(w-6+v,y) for y,v in zip(range(8,h-8,12),n(h//12+1))]+[(x,h-8+v) for x,v in zip(range(w,-1,-12),n(w//12+2))]
    i=Image.new("RGBA",(w+8,h+14)); ImageDraw.Draw(i).polygon(P,fill=bg+(255,)); i.alpha_composite(t,(35,26)); return i.rotate(rot,Image.BICUBIC,expand=True)
def finish(C,name):
    a=np.asarray(C.convert("RGB")).astype("f4"); a=np.clip(a+rng.normal(0,5,(H,W,1)),0,255).astype("u1"); cv2.imwrite(O+name,a[...,::-1],[1,94]); return a
# A
C=back("bg_soup_f",(0,700,1536,1564),1.06); t=text("FREE*","Anton-Regular.ttf",560,CREAM); shadow(C,t,84,92,10,14,30,.55)
def st(w,rot): i=Image.open(R+"stamp.webp").convert("RGBA"); return i.resize((w,round(w*i.height/i.width)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True)
p=cut("pot",890); shadow(C,p,1240,70,26,30,30,.65)
k=st(430,-7); shadow(C,k,985,728,14,20,20,.6)
l=label("AFTER $480",158,CREAM,RED,4); shadow(C,l,96,668,8,14,16,.5); finish(C,"thumbnail.jpg")
