"""Paper, thread, wire, labels, code lines, digits, phone: all drawn in code. Run from a work folder with fonts/ and apollo11/ in it."""
import cv2,numpy as np,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
rng=np.random.default_rng(7); O='assets/tex/'
def save(n,a): a=np.clip(a,0,1); cv2.imwrite(O+n+'.png',(np.dstack([a[...,2],a[...,1],a[...,0]]+([a[...,3]] if a.shape[2]==4 else []))*255+.5).astype('u1')); print(n,a.shape)
def fbm(h,w,p,seed=0,lo=2):
    r=np.random.default_rng(seed); fy=np.fft.fftfreq(h)[:,None]*h; fx=np.fft.rfftfreq(w)[None]*w; k=np.hypot(fy*max(h,w)/h,fx*max(h,w)/w); k[0,0]=1; a=k**-p; a[k<lo]=0; z=np.fft.irfft2(np.fft.rfft2(r.standard_normal((h,w)))*a,s=(h,w)); return ((z-z.mean())/z.std()).astype('f')
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],'f')
F=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s)
def pil(a): return np.asarray(a).astype('f')/255
# paper: warm stock, fibres, faint folds
H,W=2600,2000; b=hx('e8dcc4')[None,None]*(1+.020*fbm(H,W,1.3,1)+.018*fbm(H,W,.5,2)+.012*rng.standard_normal((H,W)))[...,None]
fib=np.zeros((H,W),'f'); 
for _ in range(1500): x,y=rng.uniform(0,W),rng.uniform(0,H); a=rng.uniform(0,6.3); L=rng.uniform(8,40); cv2.line(fib,(int(x),int(y)),(int(x+L*np.cos(a)),int(y+L*np.sin(a))),float(rng.uniform(-.06,.06)),1,16)
p=b*(1+cv2.GaussianBlur(fib,(0,0),.7))[...,None]; save('paper',p)
g=p.copy(); 
for i in range(0,W,100): g[:,i:i+2]*=np.array([.86,.88,.90]) if i%500 else np.array([.76,.79,.83])
for i in range(0,H,100): g[i:i+2]*=np.array([.86,.88,.90]) if i%500 else np.array([.76,.79,.83])
save('grid',g)
# dark felt / cloth with visible weave
y,x=np.mgrid[0:2400,0:2000].astype('f'); wv=.5+.25*np.sin(x*2*np.pi/9+.6*fbm(2400,2000,1,3))*np.sin(y*2*np.pi/9)+.12*np.sin((x+y)*2*np.pi/9); f=(hx('141a26')[None,None]*(.72+.5*wv*(1+.12*fbm(2400,2000,.6,4))+.05*fbm(2400,2000,1.4,5))[...,None]); save('felt',f)
# stars
s=np.zeros((2600,2600),'f'); 
for _ in range(1500): r=rng.pareto(2.6)*.55+.5; cv2.circle(s,(int(rng.uniform(0,2600)*8),int(rng.uniform(0,2600)*8)),int(min(r,3.2)*8),float(rng.uniform(.25,1)),-1,16,3)
s=cv2.GaussianBlur(s,(0,0),.8); neb=np.clip(fbm(2600,2600,1.7,6)*.5+.4,0,1.6)[...,None]*hx('18202f'); save('stars',hx('080a0f')*.9+neb*.55+s[...,None]*np.array([.95,.95,1.]))
# thread: three twisted plies. wire: polished copper
h,w=384,96; y,x=np.mgrid[0:h,0:w].astype('f'); u=(x+.5)/w*2-1; v=y/h; body=np.sqrt(np.clip(1-u*u,0,1)); ph=(v*3+np.arcsin(np.clip(u,-1,1))/np.pi*1.05); q=np.abs(((ph*1)%1)*2-1); ply=np.sqrt(np.clip(1-(q*1.02)**2,0,1)); fi=fbm(h,w,.35,8,lo=1); streak=.5+.5*np.sin(ph*2*np.pi*7+fi*.8)
sh=(.30+.70*body)*(.34+.66*ply)*(.86+.18*streak); hl=np.clip(body*ply,0,1)**6*np.exp(-((u+.28)/.33)**2); al=np.clip((1-np.abs(u)*(1.02-.05*ply))*w*.5,0,1); c=hx('e2331f')[None,None]*sh[...,None]*1.12+np.array([1,.62,.5])*hl[...,None]*.42; save('thread',np.dstack([c,al]))
sh=.18+.82*np.exp(-((u+.25)/.55)**2); hl=np.exp(-((u+.34)/.10)**2)*.9+np.exp(-((u-.62)/.12)**2)*.25; c=hx('d4552c')[None,None]*sh[...,None]*(1+.03*fi)[...,None]+np.array([1,.80,.66])*hl[...,None]; save('wire',np.dstack([c,np.clip((1-np.abs(u))*w*.5,0,1)]))
g_=hx('6d6a66')[None,None]*(.25+.75*np.exp(-((u+.25)/.6)**2))[...,None]+(np.exp(-((u+.34)/.12)**2)*.35)[...,None]; save('wiregrey',np.dstack([g_,np.clip((1-np.abs(u))*w*.5,0,1)]))
# glows and shadow blob
y,x=np.mgrid[0:512,0:512].astype('f'); r=np.hypot(x-255.5,y-255.5)/255.5; a=np.clip(1-r,0,1); save('glow',np.dstack([np.ones((512,512,3)),(a**2.4)])); save('blob',np.dstack([np.ones((512,512,3)),np.clip(1.25*a**1.1,0,1)*np.clip(a*6,0,1)]))
# dust puffs
for i in range(3):
    n=fbm(700,1000,1.55,20+i,lo=1); y,x=np.mgrid[0:700,0:1000].astype('f'); e=np.clip(1-np.hypot((x-500)/490,(y-370)/300),0,1); a=np.clip(e*1.5+n*.23*np.sqrt(e)-.22,0,1)*np.clip(e*5,0,1); L=np.clip(.62+.18*fbm(700,1000,1.3,30+i)+.30*(370-y)/370,.2,1); save(f'dust{i}',np.dstack([L[...,None]*np.array([.86,.84,.80]),a*.9]))
# torn labels
def label(n,txt,font,size,ink,stock,padx=70,pady=44,track=0,lines=1):
    f=F(font,size); L=txt.split('\n'); d=ImageDraw.Draw(Image.new('L',(8,8))); ws=[sum(d.textlength(c,f)+track for c in l) for l in L]; w=int(max(ws))+2*padx; lh=int(size*1.12); h=lh*len(L)+2*pady; im=Image.new('L',(w,h)); d=ImageDraw.Draw(im)
    for j,l in enumerate(L):
        X=padx
        for c in l: d.text((X,pady+j*lh),c,255,f); X+=d.textlength(c,f)+track
    t=pil(im); m=np.zeros((h+40,w+40),'f'); 
    def edge(N,am): z=np.cumsum(rng.standard_normal(N+200)); z=z-np.linspace(z[0],z[-1],N+200); z=cv2.GaussianBlur(z.astype('f')[None],(0,0),2)[0][100:100+N]; return z/np.abs(z).max()*am
    et,eb,el,er=edge(w+40,3),edge(w+40,3),edge(h+40,13),edge(h+40,13); y,x=np.mgrid[0:h+40,0:w+40].astype('f'); dd=np.minimum(np.minimum(y-20-et[None],h+20-y+eb[None]),np.minimum(x-22-el[:,None],w+18-x+er[:,None])); a=np.clip(dd+.5,0,1); rim=np.clip(1-np.abs(dd-4)/5,0,1)*.35
    c=hx(stock)[None,None]*(1+.03*fbm(h+40,w+40,.8,len(txt))+.02*rng.standard_normal((h+40,w+40)))[...,None]; T=np.zeros((h+40,w+40),'f'); T[20:20+h,20:20+w]=t; T*=np.clip(1.06-.12*np.abs(fbm(h+40,w+40,.5,99)),0,1); c=c*(1-T[...,None])+hx(ink)*T[...,None]; c=c+(np.array([.97,.95,.9])-c)*rim[...,None]; save(n,np.dstack([c,a]))
label('lab_waltham','WALTHAM, MASS.','InterTight-800',118,'14161c','f1e7d3',track=3); label('lab_72','72 KB','Anton-Regular',190,'f6ecd9','d92f1c',padx=60,pady=26); label('lab_3mb','3 MB','Anton-Regular',300,'14161c','f1e7d3',padx=80,pady=40); label('lab_through','THROUGH','InterTight-800',120,'f6ecd9','d92f1c',track=4); label('lab_around','AROUND','InterTight-800',120,'f6ecd9','14161c',track=4)
# real Apollo 11 source, one texture per line
src=open('apollo11/Luminary099/BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc').read().split('\n'); L=[l.split('#')[0].expandtabs(8).rstrip() for l in src]; i0=[i for i,l in enumerate(L) if l.startswith('BURNBABY')][0]; B=[l for l in L[:i0] if l.strip() and 'NOOP' not in l][-8:]; L=B+[l for l in L[i0:] if l.strip()][:14]; L=[(l.split()[0].ljust(10) if l[0]!=' ' else ' '*10)+(lambda q:q[0].ljust(7)+' '.join(q[1:]))(l.split() if l[0]==' ' else l.split()[1:]) for l in L]; open(O+'code.txt','w').write('\n'.join(L)); f=F('RobotoMono-500',64)
for i,l in enumerate(L): im=Image.new('L',(1240,96)); ImageDraw.Draw(im).text((10,6),l,255,f); t=pil(im); save(f'code{i:02d}',np.dstack([np.ones(t.shape+(3,),'f'),t]))
# whole program as a dense block of tiny code (the 72 KB square)
im=Image.new('L',(1400,1400)); d=ImageDraw.Draw(im); f2=F('RobotoMono-500',17); al=[l.split('#')[0].expandtabs(8).rstrip() for l in src]; al=[l for l in al if l.strip()]
for c in range(4):
    for r in range(66): l=al[(c*66+r)%len(al)][:30]; d.text((28+c*340,22+r*20.6),l,215,f2)
t=pil(im); c=hx('12151d')+t[...,None]*hx('efe2c9')*.85; c[:14]=c[-14:]=hx('e2331f'); c[:,:14]=c[:,-14:]=hx('e2331f'); save('block',c)
# keypad digits: segmented glow
seg={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def dig(ch):
    im=Image.new('L',(220,340)); d=ImageDraw.Draw(im); x0,x1,y0,ym,y1,t=34,186,28,170,312,21; k=lambda y:(170-y)*.09
    P=dict(a=((x0+8,y0),(x1-8,y0)),b=((x1,y0+8),(x1,ym-8)),c=((x1,ym+8),(x1,y1-8)),d=((x0+8,y1),(x1-8,y1)),e=((x0,ym+8),(x0,y1-8)),f=((x0,y0+8),(x0,ym-8)),g=((x0+12,ym),(x1-12,ym)))
    for s in seg.get(ch,''): (ax,ay),(bx,by)=P[s]; d.line([(ax+k(ay),ay),(bx+k(by),by)],255,t)
    if ch=='+': d.line([(110,110),(110,230)],255,t); d.line([(50,170),(170,170)],255,t)
    t_=pil(im.filter(ImageFilter.GaussianBlur(1.3))); return np.dstack([np.ones((340,220,1))*np.array([.70,1.,.80]),t_])
for ch in '0123456789+': save('d'+('p' if ch=='+' else ch),dig(ch))

import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
O='assets/tex/'; F=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s); K=2
# phone body with a window for the photo (3:4 at 36 of 40 units wide). 40 x 86 units, 28 px per unit
u=28*K; W,H=40*u,86*u; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,W-1,H-1),6.2*u,(58,60,66,255)); d.rounded_rectangle((.35*u,.35*u,W-.35*u,H-.35*u),5.9*u,(150,152,158,255)); d.rounded_rectangle((.6*u,.6*u,W-.6*u,H-.6*u),5.7*u,(9,10,13,255)); d.rounded_rectangle((1.5*u,1.5*u,W-1.5*u,H-1.5*u),4.9*u,(17,19,25,255)); d.rounded_rectangle((14.5*u,2.6*u,25.5*u,5.6*u),1.5*u,(3,3,4,255))
d.text((8.2*u,4.2*u),'9:41',(240,236,226,255),F('InterTight-600',int(2.3*u)),anchor='mm'); d.rounded_rectangle((30.2*u,3.3*u,34*u,5.1*u),.5*u,None,(240,236,226,255),int(.18*u)); d.rounded_rectangle((30.55*u,3.65*u,33*u,4.75*u),.25*u,(240,236,226,255)); d.rounded_rectangle((13.5*u,83.2*u,26.5*u,83.75*u),.3*u,(240,236,226,220)); im=im.resize((W//K,H//K),Image.LANCZOS); im.save(O+'phone.png')
# electroluminescent labels, aligned to the 2.75 x 3.65 glass, 300 px per unit
u=300; W,H=int(2.75*u),int(3.65*u); im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im); X=lambda x:(x-.545)*u*2; Y=lambda y:(3.775-y)*u*2
def tag(x0,x1,y,t): d.rounded_rectangle((X(x0),Y(y+.105),X(x1),Y(y-.105)),12,255); d.text((X((x0+x1)/2),Y(y)),t,0,F('InterTight-800',88),anchor='mm')
tag(.72,1.62,3.56,'COMP'); d.rounded_rectangle((X(.72),Y(3.42),X(1.62),Y(2.88)),12,None,90,5); tag(2.22,3.12,3.56,'PROG'); tag(.72,1.62,2.72,'VERB'); tag(2.22,3.12,2.72,'NOUN')
for y in(2.02,1.38,.74): d.line((X(.72),Y(y),X(3.12),Y(y)),200,7)
t=np.asarray(im.resize((W,H),Image.LANCZOS)).astype('f')/255; cv2.imwrite(O+'el.png',(np.dstack([np.ones((H,W,1))*np.array([.78,1.,.68]),t])*255).astype('u1'))
yy,xx=np.mgrid[0:600,0:600]; q=np.hypot(xx-299.5,yy-299.5); a=np.clip((292-q)/3+.5,0,1); cv2.imwrite(O+'disc.png',np.dstack([np.full((600,600,3),255.),a*255]).astype('u1'))
