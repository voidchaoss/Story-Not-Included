"""3D props as still cutouts, rendered with Blender Cycles (pip install bpy). Run from a work folder: python props.py ringA
Names: ringA ringB needle moon earth land0 land1 land2 foot ground dsky key. Writes assets/r3d/<name>.png."""
import bpy,math,sys,numpy as np,time
from mathutils import Vector
P=__import__('os').getcwd()+'/'
def reset(w,h,spp,ortho=None,cam=(0,0,10),tgt=(0,0,0),lens=60,look='AgX - Medium High Contrast'):
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o
    o.location=cam; o.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    c.clip_end=5000
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    else: c.lens=lens
    r=S.render; r.engine='CYCLES'; S.cycles.samples=spp; S.cycles.use_denoising=True; r.film_transparent=True; r.resolution_x=w; r.resolution_y=h; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='16'
    S.view_settings.view_transform='AgX'
    try: S.view_settings.look=look
    except Exception as e: print(e)
    w_=bpy.data.worlds.new('w'); S.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.65,1); w_.node_tree.nodes['Background'].inputs[1].default_value=.12
def area(loc,tgt,e,size,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); return o
def sun(rot,e,ang=.5):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); o=bpy.data.objects.new('s',l); o.rotation_euler=rot; S.collection.objects.link(o)
def mat(col,rough=.5,metal=0,bump=None,emit=None,noise_col=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if bump:
        sc,st=bump; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
        rr=nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=max(.05,rough-.15); rr.inputs['To Max'].default_value=min(1,rough+.2); nt.links.new(n.outputs[0],rr.inputs['Value']); nt.links.new(rr.outputs[0],b.inputs['Roughness'])
    if emit: b.inputs['Emission Color'].default_value=(*emit[0],1); b.inputs['Emission Strength'].default_value=emit[1]
    return m
def meshobj(v,f,m,smooth=True):
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('o',me); S.collection.objects.link(o); me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def grid(X,Y,Z,m):
    h,w=X.shape; v=np.stack([X,Y,Z],-1).reshape(-1,3).astype('f'); i=np.arange(h*w).reshape(h,w); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('g'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype('i')); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype='i')); me.update(calc_edges=True); me.shade_smooth(); me.materials.append(m)
    o=bpy.data.objects.new('g',me); S.collection.objects.link(o); return o
def rbox(x,y,z,w,h,d,r,m,seg=6):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(w,h,d); bpy.ops.object.transform_apply(location=False,scale=True); b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=seg; o.data.materials.append(m); o.data.shade_smooth(); return o
FC={}
def text(s,x,y,z,size,m,font='InterTight-600',ext=0,align='CENTER',sp=1.0,lead=.95):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=ext; c.space_character=sp; c.space_line=lead; c.font=bpy.data.fonts.load(P+f'fonts/{font}.ttf',check_existing=True); o=bpy.data.objects.new('t',c); o.location=(x,y,z); S.collection.objects.link(o); c.materials.append(m); return o
def go(n):
    t=time.time(); S.render.filepath=P+f'assets/r3d/{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n,round(time.time()-t,1),flush=True)
def fbm(h,w,sc,oct=6,seed=0,pers=.5):
    from numpy.fft import fft2,ifft2,fftfreq
    r=np.random.default_rng(seed); fy=fftfreq(h)[:,None]*h; fx=fftfreq(w)[None]*w; k=np.hypot(fy*max(h,w)/h,fx*max(h,w)/w); k[0,0]=1; a=k**(-(1+sc)); a[k<2]=0; z=np.real(ifft2(fft2(r.standard_normal((h,w)))*a)); return (z-z.mean())/z.std()
def craters(X,Y,n,rmin,rmax,seed,p=2.2):
    r=np.random.default_rng(seed); Z=np.zeros_like(X); x0,x1,y0,y1=X.min(),X.max(),Y.min(),Y.max(); dx=X[0,1]-X[0,0]; dy=Y[1,0]-Y[0,0]
    for _ in range(n):
        R=rmin*(1-r.random()*(1-(rmin/rmax)**p))**(-1/p); cx,cy=r.uniform(x0,x1),r.uniform(y0,y1); a=int((cx-x0-2.2*R)/dx),int((cx-x0+2.2*R)/dx); b=int((cy-y0-2.2*R)/dy),int((cy-y0+2.2*R)/dy); sl=np.s_[max(b[0],0):max(b[1],0),max(a[0],0):max(a[1],0)]
        if X[sl].size<9: continue
        q=np.hypot(X[sl]-cx,Y[sl]-cy)/R; Z[sl]+=R*r.uniform(.5,1)*np.where(q<1,.32*(q*q-1)+.06,.06*np.exp(-(q-1)*3.2))
    return Z
A=sys.argv[1]
if A in('ringA','ringB'):
    reset(1400,1400,80,ortho=2.75); yaw={'ringA':-48,'ringB':-20}[A]
    n,k=160,48; prof=[]; hw,hr,b=.30,.24,.07
    for j in range(k):
        th=2*math.pi*j/k; c,s=math.cos(th),math.sin(th); e=.38; prof.append((hr*abs(c)**e*np.sign(c),hw*abs(s)**e*np.sign(s)))
    v=[((.92+a)*math.cos(2*math.pi*i/n),(.92+a)*math.sin(2*math.pi*i/n),z) for i in range(n) for a,z in prof]; f=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]
    o=meshobj(v,f,mat((.075,.076,.085),.42,.25,(26,.10))); o.rotation_euler=(math.radians(12),math.radians(yaw),0)
    area((-3,4,5),(0,0,0),520,3.2,(1,.96,.9)); area((4,-1,4),(0,0,0),190,3,(.8,.88,1)); area((0,-4,1),(0,0,0),120,3,(1,.45,.35)); area((1.5,3,-3),(0,0,0),180,2,(1,1,1)); go(A)
if A=='moon':
    reset(1700,1700,28,ortho=2.02); bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=1); o=bpy.context.object; o.data.shade_smooth(); o.rotation_euler=(math.radians(97),0,math.radians(-8))
    m=mat((.5,.5,.5),1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=0; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(P+'maps/moon_1024.jpg'); im.interpolation='Cubic'
    tc=nt.nodes.new('ShaderNodeTexCoord'); prev=None
    hs=[]
    for sc,st in((7,.05),(15,.03),(34,.016),(80,.008)):
        vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=sc; vo.inputs['Randomness'].default_value=1; nt.links.new(tc.outputs['Object'],vo.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.35,)*3+(1,); e[1].position=.42; e[1].color=(.62,)*3+(1,)
        for p,c in((.2,.42),(.27,.86),(.31,.8)): q=e.new(p); q.color=(c,c,c,1)
        nt.links.new(vo.outputs['Distance'],cr.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=st; bp.inputs['Strength'].default_value=.75; nt.links.new(cr.outputs[0],bp.inputs['Height'])
        if prev: nt.links.new(prev.outputs[0],bp.inputs['Normal'])
        prev=bp
    no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=60; no.inputs['Detail'].default_value=12; nt.links.new(tc.outputs['Object'],no.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.012; nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(prev.outputs[0],bp.inputs['Normal'])
    o.data.materials.append(m)
    b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Distance'].default_value=.03; nt.links.new(im.outputs[0],b2.inputs['Height']); nt.links.new(bp.outputs[0],b2.inputs['Normal']); nt.links.new(b2.outputs[0],b.inputs['Normal'])
    g=nt.nodes.new('ShaderNodeBrightContrast'); g.inputs['Contrast'].default_value=.35; g.inputs['Bright'].default_value=.05; nt.links.new(im.outputs[0],g.inputs[0]); nt.links.new(g.outputs[0],b.inputs['Base Color'])
    S.world.node_tree.nodes['Background'].inputs[1].default_value=.015; sun((math.radians(24),math.radians(-50),0),4.6); go('moon')
if A.startswith('land'):
    i=int(A[4]); W=3400; H=1300; reset(W,H,40,cam=(0,-30,[2.6,4.2,7][i]),tgt=(0,60,[-1,1,4][i]),lens=44)
    y0,y1,am,cr=[(-26,-4,.28,260),(2,60,1.1,420),(70,320,13,220)][i]; xw=[26,70,330][i]; X,Y=np.meshgrid(np.linspace(-xw,xw,1700),np.linspace(y0,y1,900)); Z=fbm(900,1700,[1.1,1.15,1.3][i],seed=5+i)*am*.55+craters(X,Y,cr,[.12,.4,3][i],[2.2,6,26][i],9+i)
    if i==2: Z+=np.exp(-((X+120)/80)**2)*22+np.exp(-((X-170)/70)**2)*30
    fall=np.clip((Y-y0)/(y1-y0),0,1); Z-=np.where(fall>.9,(fall-.9)*10*am*2.5,0); m=mat((.30,.295,.285),.95,0,([9,4,.6][i],.35)); grid(X,Y,Z,m); S.world.node_tree.nodes['Background'].inputs[1].default_value=.02; sun((math.radians(20),math.radians(-74),0),7); go(A)
if A in('foot','ground'):
    reset(*((1728,2240,30) if A=='foot' else (1296,1680,28)),ortho=2.8); h,w=1960,1512; X,Y=np.meshgrid(np.linspace(-1.12,1.12,w),np.linspace(-1.45,1.45,h))
    t=(Y+.98)/1.96; tt=np.linspace(-.3,1.3,1601); bs=np.interp(tt,[0,.12,.25,.42,.58,.72,.86,1],[.315,.32,.325,.292,.325,.38,.385,.36]); gk=np.exp(-.5*(np.arange(-150,151)/50)**2); bs=np.convolve(np.pad(bs,150,'edge'),gk/gk.sum(),'valid'); hw=np.interp(t,tt,bs)*np.sqrt(np.clip(1-(np.clip(.17-t,0,1)/.17)**2,0,1))*np.sqrt(np.clip(1-(np.clip(t-.78,0,1)/.22)**2,0,1)); cx=np.interp(t,[0,.4,.75,1],[0,.015,-.03,-.015]); d=hw-np.abs(X-cx); d=np.where((t>0)&(t<1),d,-.3)
    from numpy.fft import fft2,ifft2,fftfreq
    def bl(a,s): fy=fftfreq(a.shape[0])[:,None]; fx=fftfreq(a.shape[1])[None]; return np.real(ifft2(fft2(a)*np.exp(-2*(math.pi*s)**2*(fx*fx+fy*fy))))
    mk=(d>0).astype(float); inner=(d>.055).astype(float); ribs=((t*11.5)%1<.52).astype(float)*inner
    n1=fbm(h,w,.9,seed=3); n2=fbm(h,w,.35,seed=4); r=np.random.default_rng(1)
    K=1. if A=='foot' else 0.; mk=mk*K; ribs=ribs*K
    Z=-.105*bl(mk,5)+.062*bl(ribs,4)*(1+.18*n1)+.045*(bl(mk,26)-bl(mk,9)).clip(0)+.012*n1+.0035*n2+.02*fbm(h,w,1.6,seed=8)+craters(X,Y,420,.008,.05,6)*.5*(1-bl(mk,8))
    for _ in range(900):
        px,py,rr=r.integers(8,w-8),r.integers(8,h-8),r.uniform(1.5,6)
        if mk[py,px]>.5 and r.random()<.75: continue
        a=np.s_[max(0,py-8):py+9,max(0,px-8):px+9]; q=((X[a]-X[py,px])**2+(Y[a]-Y[py,px])**2)/((rr*2.24/w)**2); Z[a]+=np.sqrt(np.clip(1-q,0,1))*rr*2.24/w*.9
    grid(X,Y,Z,mat((.27,.265,.255),.97,0,(140,.25))); S.world.node_tree.nodes['Background'].inputs[1].default_value=.05; sun((math.radians(24),math.radians(-68),0),6.2,.8); go(A)
if A=='needle':
    reset(900,3200,110,ortho=10.4); L=10; prof=[(0,.0),(.6,.05),(2,.115),(5,.15),(8,.165),(8.8,.19),(9.4,.202),(10,.2)]; ys=np.r_[np.linspace(0,9.6,200),9.6+.4*np.sin(np.linspace(0,math.pi/2,41)[1:])]; rs=np.interp(ys,*zip(*prof)); rs=np.convolve(np.pad(rs,6,'edge'),np.ones(13)/13,'valid')*np.sqrt(np.clip(1-(np.clip(ys-9.6,0,1)/.4)**2,0,1)); rs[0]=0; n=48
    v=[(rs[i]*math.cos(a),ys[i]-5,rs[i]*math.sin(a)*.8) for i in range(240) for a in np.linspace(0,2*math.pi,n,endpoint=False)]; f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(239) for j in range(n)]
    o=meshobj(v,f,mat((.72,.73,.76),.16,1,(60,.03))); bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,location=(0,4.0,0)); c=bpy.context.object; c.scale=(.098,.62,1); c.hide_render=True; b=o.modifiers.new('b','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; b.solver='EXACT'
    area((-4,2,5),(0,0,0),420,1.2,sy=9); area((3.5,-1,3),(0,0,0),240,.7,(1,.86,.8),sy=9); area((2.2,0,6),(0,0,0),70,1.6,(.85,.9,1),sy=9); area((0,0,-5),(0,0,0),200,5); go('needle')
if A=='dsky':
    reset(1700,1870,44,ortho=8.8); body=mat((.30,.31,.30),.5,.1,(38,.05)); dark=mat((.035,.036,.036),.42,.1,(50,.04)); key=mat((.055,.055,.058),.38,0,(60,.04)); wh=mat((.85,.84,.8),.6); gl=mat((.008,.014,.010),.10); lamp=mat((.40,.39,.34),.35)
    rbox(0,0,-.5,7.7,8.4,1,.16,body); rbox(-1.92,1.95,.02,3.05,3.95,.2,.08,dark); rbox(1.92,1.95,.02,3.05,3.95,.2,.08,dark); rbox(1.92,1.95,.1,2.75,3.65,.12,.04,gl); rbox(0,-2.15,.0,7.25,3.45,.14,.08,dark)
    for sx in(-3.62,3.62):
        for sy in(-3.98,0.0-.18,3.98): bpy.ops.mesh.primitive_cylinder_add(radius=.1,depth=.12,location=(sx,sy,.02)); q=bpy.context.object; q.data.materials.append(mat((.5,.5,.5),.3,1))
    LL=[['UPLINK\nACTY','NO ATT','STBY','KEY REL','OPR ERR','',''],['TEMP','GIMBAL\nLOCK','PROG','RESTART','TRACKER','ALT','VEL']]
    for c in range(2):
        for r in range(7):
            x=-2.64+c*1.44; y=3.62-r*.555; rbox(x,y,.13,1.32,.47,.1,.03,lamp)
            if LL[c][r]: text(LL[c][r],x,y,.19,.17,mat((.03,.03,.03),.6),'InterTight-600')
    K=[(-3.02,-1.65,'VERB'),(-3.02,-2.65,'NOUN')]+[(-2.02,-1.15-i,s) for i,s in enumerate('+−0')]+[(-1.01,-1.15-i,s) for i,s in enumerate('741')]+[(0,-1.15-i,s) for i,s in enumerate('852')]+[(1.01,-1.15-i,s) for i,s in enumerate('963')]+[(2.02,-1.15-i,s) for i,s in enumerate(['CLR','PRO','KEY\nREL'])]+[(3.02,-1.65,'ENTR'),(3.02,-2.65,'RSET')]
    for x,y,s in K: rbox(x,y,.24,.9,.9,.36,.09,key); text(s,x,y,.424,.6 if len(s)==1 else .25,wh,'InterTight-600')
    area((-5,6,7),(0,0,0),900,3,(1,.96,.9)); area((6,-3,6),(0,0,0),180,3,(.8,.88,1)); area((0,9,3),(0,1,0),240,6); go('dsky')
if A=='key':
    reset(1600,1263,48,cam=(0,-5.4,6.6),tgt=(0,.1,.15),lens=62); m=mat((.72,.69,.62),.45,0,(70,.03)); v=[];f=[]; n=64
    def ring(w,h,r,z,cy=0,dish=0): return [(math.copysign(abs(math.cos(a))**r,math.cos(a))*w,math.copysign(abs(math.sin(a))**r,math.sin(a))*h+cy,z-dish) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    rs=[ring(2.05,1.3,.24,0),ring(2.05,1.3,.24,.12),ring(1.78,1.05,.26,1.12,.05),ring(1.70,.98,.27,1.21,.05),ring(1.60,.88,.3,1.225,.05),ring(1.1,.6,.5,1.17,.05),ring(.4,.2,.8,1.15,.05),ring(.001,.001,1,1.148,.05)]
    for q in rs: v+=q
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rs)-1) for j in range(n)]; o=meshobj(v,f,m); sm=o.modifiers.new('s','SUBSURF'); sm.levels=2; sm.render_levels=3
    t=text('DELETE',0,.05,1.176,.62,mat((.05,.045,.04),.6),'InterTight-600',sp=1.02); area((-4,3,6),(0,0,0),520,2.2,(1,.95,.88)); area((5,1,3),(0,0,0),120,2,(.75,.85,1)); area((0,-6,2),(0,0,0),90,3,(1,.45,.35)); go('key')

if A=='earth':
    reset(1200,1200,36,ortho=2.12,look='AgX - Base Contrast'); bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=1); o=bpy.context.object; o.data.shade_smooth(); o.rotation_euler=(math.radians(68),math.radians(8),math.radians(150)); m=mat((.5,.5,.5),.55); o.data.materials.append(m); nt=m.node_tree; b=nt.nodes['Principled BSDF']; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(P+'maps/earth-blue-marble.jpg'); im.interpolation='Cubic'
    tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=14; no.inputs['Roughness'].default_value=.62; no.inputs['Distortion'].default_value=1.1; nt.links.new(tc.outputs['Object'],no.inputs['Vector']); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.50; r.color_ramp.elements[1].position=.68; nt.links.new(no.outputs[0],r.inputs[0]); mx=nt.nodes.new('ShaderNodeMixRGB'); mx.inputs[2].default_value=(.85,.87,.9,1); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(im.outputs[0],mx.inputs[1]); nt.links.new(mx.outputs[0],b.inputs['Base Color'])
    S.world.node_tree.nodes['Background'].inputs[1].default_value=.01; sun((math.radians(-20),math.radians(-62),0),5.5); go('earth')
