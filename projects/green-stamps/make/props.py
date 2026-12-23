"""3D props as still cutouts, rendered with Blender Cycles (pip install bpy, free). python props.py OUTDIR name [name ...]
One light setup for all: key from the upper left, so every cutout's shadow falls to the lower right."""
import bpy, math, sys, os, time
from mathutils import Vector
OUT, FONTS = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
def rgb(h): h = h.lstrip("#"); return tuple(((int(h[i:i+2], 16)/255 + .055)/1.055)**2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16)/255/12.92 for i in (0, 2, 4))
INK, CREAM, MANILA, GREEN = "#13211b", "#efe8d8", "#d9b982", "#0f9d58"
def reset(w, h, scale, spp=72, el=9, az=0, tgt=(0, 0, 0), dist=30, world=.35, lens=None):
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); S.collection.objects.link(o); S.camera = o
    e, a = math.radians(el), math.radians(az); t = Vector(tgt); o.location = t + Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*dist; o.rotation_euler = (t - o.location).to_track_quat("-Z", "Y").to_euler(); c.clip_end = 500
    if lens: c.lens = lens
    else: c.type = "ORTHO"; c.ortho_scale = scale
    r = S.render; r.engine = "CYCLES"; S.cycles.samples = max(24, spp*6//10); S.cycles.use_adaptive_sampling = True; S.cycles.use_denoising = True; S.cycles.max_bounces = 8; r.film_transparent = True; r.resolution_x, r.resolution_y = w, h; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.threads_mode = "FIXED"; r.threads = 2
    S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    W = bpy.data.worlds.new("w"); S.world = W; W.use_nodes = True; n = W.node_tree; b = n.nodes["Background"]; b.inputs[1].default_value = world; tc = n.nodes.new("ShaderNodeTexCoord"); sep = n.nodes.new("ShaderNodeSeparateXYZ"); cr = n.nodes.new("ShaderNodeValToRGB"); n.links.new(tc.outputs["Generated"], sep.inputs[0]); n.links.new(sep.outputs[2], cr.inputs[0]); E = cr.color_ramp.elements; E[0].position = .0; E[0].color = (.10, .11, .10, 1); E[1].position = 1; E[1].color = (1, .98, .93, 1); n.links.new(cr.outputs[0], b.inputs[0])
def area(loc, tgt, e, size, col=(1, .97, .92), sy=None):
    l = bpy.data.lights.new("a", "AREA"); l.energy = e; l.size = size; l.color = col
    if sy: l.shape = "RECTANGLE"; l.size_y = sy
    o = bpy.data.objects.new("a", l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(o); return o
def lights(k=1., r=4.):
    area((-r*1.3, -r*1.5, r*1.7), (0, 0, 0), 60*r*r*k, r*.9); area((r*1.6, -r*.8, r*.6), (0, 0, 0), 14*r*r*k, r*1.1, (.86, .95, .93)); area((r*.6, r*1.5, r*1.4), (0, 0, 0), 30*r*r*k, r*.8)
def mat(col, rough=.5, metal=0, trans=0, bump=None, coat=0, emit=0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; n = m.node_tree; b = n.nodes["Principled BSDF"]; c = rgb(col) if isinstance(col, str) else col; I = b.inputs; I["Base Color"].default_value = (*c, 1); I["Roughness"].default_value = rough; I["Metallic"].default_value = metal; I["Transmission Weight"].default_value = trans; I["Coat Weight"].default_value = coat
    if trans: I["IOR"].default_value = 1.46
    if emit: I["Emission Color"].default_value = (*c, 1); I["Emission Strength"].default_value = emit
    if bump: t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = bump[0]; t.inputs["Detail"].default_value = 6; p = n.nodes.new("ShaderNodeBump"); p.inputs["Strength"].default_value = bump[1]; n.links.new(t.outputs[0], p.inputs["Height"]); n.links.new(p.outputs[0], b.inputs["Normal"])
    return m
def picture(path, rough=.6, emit=0, coat=0):
    m = mat("#ffffff", rough, coat=coat); n = m.node_tree; b = n.nodes["Principled BSDF"]; t = n.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.extension = "EXTEND"; n.links.new(t.outputs[0], b.inputs["Base Color"])
    if emit: n.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m
def mesh(v, f, m, smooth=True, uv=None):
    me = bpy.data.meshes.new("m"); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new("o", me); S.collection.objects.link(o); me.materials.append(m)
    if uv: L = me.uv_layers.new(); [setattr(L.data[l], "uv", uv[me.loops[l].vertex_index]) for p in me.polygons for l in p.loop_indices]
    if smooth: me.shade_smooth()
    return o
def lathe(P, m, n=160, x=0, y=0, uv=False, sub=1):
    k = len(P); v = [(x + r*math.cos(2*math.pi*i/n), y + r*math.sin(2*math.pi*i/n), z) for i in range(n + (1 if uv else 0)) for r, z in P]; N = n + 1 if uv else n; f = [(i*k + j, ((i+1) % N)*k + j, ((i+1) % N)*k + j+1, i*k + j+1) for i in range(n) for j in range(k-1)]
    U = [(i/n, (z - P[0][1])/(P[-1][1] - P[0][1] + 1e-9)) for i in range(N) for r, z in P] if uv else None; o = mesh(v, f, m, uv=U)
    if sub: b = o.modifiers.new("s", "SUBSURF"); b.levels = b.render_levels = sub
    return o
def box(x, y, z, w, d, h, m, r=.03, rot=0, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.rotation_euler[2] = math.radians(rot)
    if r: b = o.modifiers.new("b", "BEVEL"); b.width = r; b.segments = seg
    o.data.materials.append(m); o.data.shade_smooth() if r else None; return o
def tube(P, r, m, res=24, flat=1.):
    c = bpy.data.curves.new("c", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 8; c.resolution_u = res; s = c.splines.new("NURBS"); s.points.add(len(P)-1); s.order_u = 4; s.use_endpoint_u = True; c.use_fill_caps = True
    for p, q in zip(s.points, P): p.co = (*q[:3], 1); p.radius = q[3] if len(q) > 3 else 1
    o = bpy.data.objects.new("c", c); S.collection.objects.link(o); c.materials.append(m); return o
def plane(x, y, z, w, h, m, rx=90, rz=0):
    v = [(-w/2, -h/2, 0), (w/2, -h/2, 0), (w/2, h/2, 0), (-w/2, h/2, 0)]; o = mesh(v, [(0, 1, 2, 3)], m, False, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.location = (x, y, z); o.rotation_euler = (math.radians(rx), 0, math.radians(rz)); return o
def text(s, x, y, z, size, m, font="Ultra-400", rx=90, ext=.02, rz=0):
    c = bpy.data.curves.new("t", "FONT"); c.body = s; c.size = size; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = ext; c.font = bpy.data.fonts.load(f"{FONTS}/{font}.ttf", check_existing=True); o = bpy.data.objects.new("t", c); o.location = (x, y, z); o.rotation_euler = (math.radians(rx), 0, math.radians(rz)); S.collection.objects.link(o); c.materials.append(m); return o
def go(n): t = time.time(); S.render.filepath = f"{OUT}/{n}.png"; bpy.ops.render.render(write_still=True); print("OK", n, round(time.time() - t, 1), flush=True)
steel = lambda r=.16: mat((.62, .64, .63), r, 1); black = lambda: mat("#151817", .32, coat=.4)

def pot(az=0, name="pot"):
    reset(1300, 1500, 4.3, 100, el=10, tgt=(.05, 0, 1.68), world=1.0); lights(.8); E = S.world.node_tree.nodes["Color Ramp"].color_ramp.elements; E[0].position = .40; E[0].color = (.05, .06, .055, 1); E[1].position = .56; E[1].color = (.80, .84, .80, 1)
    area((-3.2, -2.2, 2.2), (0, 0, 1.7), 90, .55, sy=3.6); area((2.6, -3.4, 2.0), (0, 0, 1.6), 40, .35, (1, 1, 1), 3.2)            # two tall strips: the long highlights that say 'polished steel'
    st = steel(.13); b = [(0, 0), (.98, 0), (1.03, .03), (1.03, .16), (.99, .20), (.985, .23), (1.0, .30), (.985, .8), (.93, 1.5), (.865, 2.1), (.82, 2.45), (.80, 2.52), (.83, 2.56), (.83, 2.60), (.80, 2.62)]
    lathe(b, st); lathe([(1.036, .05), (1.05, .06), (1.05, .13), (1.036, .14)], black()); lathe([(.80, 2.60), (.83, 2.63), (.83, 2.67), (.76, 2.72), (.60, 2.83), (.38, 2.92), (.20, 2.95), (.0, 2.96)], st)
    lathe([(.0, 2.93), (.17, 2.94), (.18, 2.99), (.13, 3.02), (.13, 3.05), (.20, 3.13), (.21, 3.22), (.16, 3.31), (.07, 3.35), (0, 3.355)], mat((.93, .97, .95), .03, 0, 1))                                                # the glass knob
    # spout: a tapered triangle that leaves the body high up, on the left
    n = 24; R = []
    for i in range(n + 1):
        u = i/n; z = 1.35 + 1.22*u; body = .945 - (z - 1.35)*.115; reach = .62*u**1.25; hw = .30*(1 - .52*u)*(.25 + .75*min(1, u*3.2)); R.append((-body - reach, z, hw, body))
    v, f = [], []
    for i, (x, z, hw, body) in enumerate(R):
        for j in range(9): t = j/8*2 - 1; v.append((x + (abs(t)**1.9)*(-x - math.sqrt(max(.01, body**2 - hw**2)))*1.0, hw*t, z))
    for i in range(n):
        for j in range(8): f.append((i*9 + j, i*9 + j + 1, (i+1)*9 + j + 1, (i+1)*9 + j))
    o = mesh(v, f, st); q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .025; q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 1
    tube([(.80, 0, 2.38, .9), (1.12, 0, 2.52, 1.05), (1.62, 0, 2.42, 1.2), (1.74, 0, 1.9, 1.15), (1.60, 0, 1.25, 1.0), (1.36, 0, .92, .95), (1.10, 0, .78, .85), (.96, 0, .76, .8)], .135, black()); lathe([(0, -.16), (.94, -.16), (1.02, -.13), (1.05, -.04), (1.04, .05), (1.0, .07), (0, .07)], black()); box(-.55, -.90, -.04, .26, .14, .11, mat("#c9cdc6", .3, .5), .02); tube([(.80, 0, 2.38), (1.0, 0, 2.44), (1.12, 0, 2.50)], .09, st)
    box(.92, 0, 2.40, .22, .16, .10, st, .03); go(name)
def lamp(on=False):
    reset(1000, 1300, 4.1, 80, tgt=(0, 0, 1.75), world=.35 if not on else .10); lights(1 if not on else .25)
    lathe([(0, 0), (.62, 0), (.66, .04), (.64, .10), (.40, .16), (.17, .24), (.12, .34), (.20, .50), (.36, .72), (.42, .95), (.36, 1.2), (.18, 1.42), (.09, 1.5), (.09, 1.62), (.0, 1.63)], mat("#c9cdc6", .22, coat=.8)); lathe([(.05, 1.6), (.05, 2.0)], steel(.25))
    sh = mat("#efe6d0", .85, bump=(60, .15), emit=0 if not on else 2.3); o = lathe([(1.12, 1.72), (.98, 2.2), (.80, 2.85), (.66, 3.25)], sh, sub=0); q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .02
    lathe([(1.125, 1.71), (1.135, 1.72), (1.125, 1.78), (1.115, 1.775)], mat(GREEN, .7)); lathe([(.667, 3.20), (.677, 3.21), (.665, 3.26), (.655, 3.25)], mat(GREEN, .7))
    if on: area((0, 0, 1.70), (0, 0, 0), 45, .8, (1, .86, .62))
    go("lamp_on" if on else "lamp")
def glass():
    reset(700, 900, 2.5, 160, tgt=(0, 0, 1.0), el=12, world=.9); lights(.9)
    lathe([(0, 0), (.44, 0), (.47, .03), (.49, .10), (.56, .9), (.62, 1.95), (.615, 1.98), (.60, 1.96), (.54, .9), (.465, .24), (.40, .20), (0, .19)], mat((.96, .99, .97), .02, 0, 1)); lathe([(.608, 1.55), (.612, 1.56), (.622, 1.74), (.618, 1.745)], mat(GREEN, .4)); go("glass")
def can(name, lab):
    reset(620, 820, 2.35, 64, tgt=(0, 0, 1.0), el=11); lights(1); st = steel(.28)
    lathe([(0, .02), (.60, .02), (.66, .0), (.68, .03), (.66, .07), (.655, .08)], st); lathe([(.655, 1.92), (.66, 1.93), (.68, 1.97), (.66, 2.0), (.62, 1.99), (.60, 1.95), (0, 1.95)], st); o = lathe([(.652, .08), (.652, 1.92)], picture(lab, .42), uv=True, sub=0); o.rotation_euler[2] = math.radians(135); go(name)
def carton(name, front, side, w, d, h, az=28, roof=False):
    reset(700, 900, h*(1.62 if roof else 1.28), 64, tgt=(0, 0, h/2 + (.42 if roof else 0)), el=11, az=0); lights(1.); a = math.radians(-az); m1, m2 = picture(front, .5), picture(side, .5); base = box(0, 0, h/2, w - .01, d - .01, h - .01, mat(CREAM, .6), .0, -az)
    n = Vector((math.sin(a), -math.cos(a), 0)); p = plane(n.x*d/2*1.001 + 0, n.y*d/2*1.001, h/2, w, h, m1, 90, -az); s = Vector((math.cos(a), math.sin(a), 0)); plane(s.x*w/2*1.001, s.y*w/2*1.001, h/2, d, h, m2, 90, -az + 90)
    if roof:
        R = lambda x, y, z: (x*math.cos(a) - y*math.sin(a), x*math.sin(a) + y*math.cos(a), z); c = mat(CREAM, .5); V = [R(-w/2, -d/2, h), R(w/2, -d/2, h), R(w/2, d/2, h), R(-w/2, d/2, h), R(-w/2, 0, h + d*.55), R(w/2, 0, h + d*.55), R(-w/2, 0, h + d*.80), R(w/2, 0, h + d*.80)]; mesh(V, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (4, 5, 7, 6)], c, False)
    go(name)
def bread():
    reset(1100, 760, 3.5, 72, tgt=(0, 0, .72), el=12); lights(1.); m = mat("#c98d4c", .7, bump=(9, .25))
    n, k = 40, 28; V = []
    for i in range(n + 1):
        u = i/n*2 - 1; e = (1 - abs(u)**5)**.35
        for j in range(k): t = 2*math.pi*j/k; c, s = math.cos(t), math.sin(t); y = .56*e*abs(c)**.6*(1 if c > 0 else -1); z = .55*e*abs(s)**.7*(1 if s > 0 else -.9) + .52 + (.16*e if s > .2 else 0); V.append((u*1.5, y, max(.02, z)))
    o = mesh(V, [(i*k + j, i*k + (j+1) % k, (i+1)*k + (j+1) % k, (i+1)*k + j) for i in range(n) for j in range(k)], m); q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 1; o.rotation_euler[2] = math.radians(-14)
    w = mesh([(-.62, 0, 0), (.62, 0, 0)], [], mat(GREEN)); P = []
    for i in range(2):
        x = (-.55, .55)[i]
        for j in range(k + 1): t = 2*math.pi*(j % k)/k; c, s = math.cos(t), math.sin(t); P.append((x, .575*abs(c)**.6*(1 if c > 0 else -1), max(.01, .565*abs(s)**.7*(1 if s > 0 else -.9) + .52 + (.165 if s > .2 else 0))))
    o = mesh(P, [(j, j + 1, k + 2 + j, k + 1 + j) for j in range(k)], mat("#e9e2cf", .35, coat=.5)); o.rotation_euler[2] = math.radians(-14); go("bread")
def olives():
    reset(760, 1080, 3.1, 150, tgt=(0, 0, 1.3), el=8, world=.7); lights(.9); import random; random.seed(4); g = mat("#6f7f33", .35, coat=.6); red = mat("#a8402c", .4)
    for i in range(120):
        a = random.uniform(0, 6.28); r = .50*math.sqrt(random.random()); z = .22 + 1.62*(i/120) ; bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=.155, location=(r*math.cos(a), r*math.sin(a), z)); o = bpy.context.object; o.scale = (1, 1, 1.18); o.rotation_euler = (random.uniform(0, 3), random.uniform(0, 3), 0); o.data.materials.append(g); o.data.shade_smooth()
    lathe([(0, 0), (.62, 0), (.69, .05), (.70, .15), (.70, 1.85), (.66, 2.02), (.54, 2.12), (.54, 2.30)], mat((.95, .98, .93), .02, 0, 1)); lathe([(0, 2.46), (.52, 2.46), (.58, 2.43), (.585, 2.20), (.56, 2.18)], mat("#d8d3c3", .3, .6)); go("olives")
def crate():
    reset(1000, 860, 3.3, 72, tgt=(0, 0, .95), el=14, az=0); lights(1.); m = [mat(c, .8, bump=(5, .35)) for c in ("#b98f5c", "#c79c68", "#ab8250")]; a = 24
    R = math.radians(-a); q = lambda x, y, z: (x*math.cos(R) - y*math.sin(R), x*math.sin(R) + y*math.cos(R), z)
    box(0, 0, .95, 2.05, 1.45, 1.75, mat("#5b4128", .9), .01, -a)
    for i in range(5):
        z = .20 + i*.375
        box(*q(0, -.76, z), 2.2, .06, .33, m[i % 3], .015, -a); box(*q(1.07, 0, z), .06, 1.5, .33, m[(i+1) % 3], .015, -a)
    for x in (-1.03, 1.03): box(*q(x, -.80, .95), .16, .06, 1.9, m[1], .015, -a)
    for y in (-.68, .68): box(*q(1.11, y, .95), .06, .16, 1.9, m[2], .015, -a)
    for i in range(5): box(*q(0, -.58 + i*.29, 1.90), 2.2, .25, .05, m[i % 3], .01, -a)
    text("S&H", *q(0, -.80, .95), .62, mat("#2c3a32", .8), rx=90, ext=.002, rz=-a); go("crate")
def scale():
    br = lambda: mat("#b9a57a", .28, 1)
    reset(900, 1500, 5.6, 72, tgt=(0, 0, 2.5), el=8); st = br(); lights(1.); lathe([(0, 0), (1.15, 0), (1.2, .06), (1.18, .16), (.9, .24), (.35, .34), (.16, .5), (.12, .8), (.17, .95), (.12, 1.1), (.10, 3.6), (.10, 4.3), (.2, 4.4), (.12, 4.5), (.10, 4.7), (0, 4.75)], st); go("scale_post")
    reset(1700, 420, 6.6, 72, tgt=(0, 0, 0), el=4); st = br(); lights(1.); tube([(-3.0, 0, .0, .6), (-2.2, 0, .20, .9), (-.9, 0, .02, 1.2), (0, 0, .16, 1.6), (.9, 0, .02, 1.2), (2.2, 0, .20, .9), (3.0, 0, .0, .6)], .075, st); [lathe([(0, -.12), (.08, -.10), (.11, 0), (.08, .10), (0, .12)], st, x=x) for x in (-3.0, 0, 3.0)]; bpy.ops.mesh.primitive_uv_sphere_add(radius=.17, location=(0, -.05, .12)); bpy.context.object.data.materials.append(st); bpy.context.object.data.shade_smooth(); go("scale_beam")
    reset(1000, 1100, 3.3, 72, tgt=(0, 0, -1.25), el=10); st = br(); lights(1.); lathe([(0, -2.62), (.5, -2.60), (1.05, -2.46), (1.32, -2.24), (1.36, -2.22), (1.34, -2.20), (1.0, -2.40), (.5, -2.53), (0, -2.55)], st)
    for k in range(3): a = math.radians(90 + 120*k + 18); tube([(0, 0, 0), (.65*math.cos(a), .65*math.sin(a), -1.1), (1.32*math.cos(a), 1.32*math.sin(a), -2.21)], .018, st)
    go("scale_pan")
def coin(val, col, name, unit="CENTS"):
    # our own plain coin: value and unit, reeded rim
    reset(700, 700, 2.3, 72, tgt=(0, 0, 0), el=0, world=.9); lights(1.); area((-2.5, -3, 2.5), (0, 0, 0), 60, .6, sy=3); m = mat(col, .24, 1); face = mat(tuple(min(1, c*1.18) for c in col), .52, .55); dark = mat("#22302a" if col[0] - col[2] < .3 else "#34160a", .45); n = 120
    v, f = [], []; P = [(0, -.02), (.86, -.02), (.90, -.09), (.985, -.10), (1.0, -.06), (1.0, .06)]
    for i in range(n):
        a = 2*math.pi*i/n
        for r, y in P: rr = r*(1 if r < .99 else (1.0 if i % 2 else .985)); v.append((rr*math.cos(a), y, rr*math.sin(a)))
    k = len(P); f = [(i*k + j, i*k + j + 1, ((i+1) % n)*k + j + 1, ((i+1) % n)*k + j) for i in range(n) for j in range(k-1)]; mesh(v, f, m, False); lathe_face = mesh([(0, -.024, 0)] + [(.855*math.cos(2*math.pi*i/n), -.024, .855*math.sin(2*math.pi*i/n)) for i in range(n)], [(0, 1 + (i+1) % n, 1 + i) for i in range(n)], face, False)
    text(val, 0, -.05, .14, .98 if len(val) > 1 else 1.15, dark, ext=.045); text(unit, 0, -.05, -.50, .27, dark, "BarlowCondensed-700", ext=.035)
    for i in range(44): a = 2*math.pi*i/44; bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=.022, location=(.80*math.cos(a), -.03, .80*math.sin(a))); bpy.context.object.data.materials.append(m)
    go(name)
def cup():
    reset(720, 800, 2.6, 72, tgt=(0, 0, 1.0), el=12); lights(1.); m = mat("#26382f", .3, coat=.7); lathe([(1.0, 0), (1.03, .02), (1.03, .14), (.98, .18), (.80, 1.7), (.74, 1.84), (.60, 1.92), (.30, 1.95), (0, 1.94)], m); lathe([(.905, .82), (.918, .83), (.880, 1.16), (.868, 1.165)], mat(CREAM, .5)); go("cup")
def reader(on=False):
    reset(900, 1300, 3.7, 90, tgt=(0, 0, 1.55), el=16, world=.5); lights(1.); m = mat("#20282a", .38, coat=.3); box(0, 0, 1.55, 1.7, .42, 3.0, m, .14, seg=8); box(0, -.215, 2.25, 1.40, .02, 1.15, mat("#0b1210", .12, coat=1), .04); box(0, -.228, 2.25, 1.24, .01, .98, mat("#cfe9da" if on else "#2c3b36", .3, emit=1.1 if on else .15), .02)
    for r in range(4):
        for c in range(3): box(-.43 + c*.43, -.225, 1.33 - r*.28, .34, .05, .19, mat("#d5d8d2", .5) if r < 3 else mat(("#8d918c", "#d5d8d2", GREEN)[c], .5), .04)
    [box(-.36 + i*.24, -.225, 2.93, .13, .03, .045, mat(GREEN if on else "#33433c", .3, emit=4 if on else 0), .015) for i in range(4)]; go("reader_on" if on else "reader")
def bag():
    reset(900, 1200, 3.5, 80, tgt=(0, 0, 1.5), el=12); lights(1.); import random; random.seed(3); m = mat("#b98a55", .85, bump=(3.2, .55)); a = math.radians(-22); w, d, h = 1.75, 1.05, 2.7; R = lambda x, y, z: (x*math.cos(a) - y*math.sin(a), x*math.sin(a) + y*math.cos(a), z); n = 60; k = 26; V, F = [], []
    def edge(s):
        s = s % 1*4; t = s % 1; return [(-w/2 + w*t, -d/2), (w/2, -d/2 + d*t), (w/2 - w*t, d/2), (-w/2, d/2 - d*t)][int(s)]
    for i in range(k + 1):
        z = h*i/k
        for j in range(n): x, y = edge(j/n); s = 1 + .012*math.sin(j*.9 + i*1.7) + .02*(i/k)*math.sin(j*2.1); zz = z + (.05*(1 if j % 2 else -1) if i == k else 0); V.append(R(x*s, y*s, zz))
    F = [(i*n + j, i*n + (j+1) % n, (i+1)*n + (j+1) % n, (i+1)*n + j) for i in range(k) for j in range(n)]; o = mesh(V, F, m, False); q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .02; go("bag")
def store(kind, lit):
    I = os.path.join(os.path.dirname(OUT.rstrip("/")), "win"); reset(1700, 1500, 9.2, 96, tgt=(0, 0, 3.6), el=5, world=.55 if lit else .16); lights(1. if lit else .16, 7)
    wall = mat("#d9d2c0" if kind == "a" else "#a9b3ab", .8, bump=(24, .12)); trim = mat("#20332a", .5); box(0, 1, 3.3, 8.6, 2, 6.6, wall, .02); box(0, -.05, 6.55, 8.9, .5, .28, trim, .04); box(0, -.03, .30, 8.6, .3, .6, mat("#5d665f", .8), .02)
    em = 1.0 if lit else .03
    for x in (-2.75, 2.75): box(x, -.05, 2.35, 2.75, .16, 3.35, trim, .03); plane(x, -.14, 2.35, 2.5, 3.1, picture(f"{I}/win_{'l' if x < 0 else 'r'}.png", .25, em, 1))
    box(0, -.05, 2.05, 2.1, .16, 4.0, trim, .03); [plane(x, -.14, 2.0, .86, 3.6, picture(f"{I}/door.png", .2, em, 1)) for x in (-.47, .47)]; [box(x, -.2, 1.9, .05, .06, .9, steel(.2), .02) for x in (-.09, .09)]
    if kind == "a":
        for i in range(12):
            x = -4.5 + i*.75; v = [(x, -.1, 4.55), (x + .75, -.1, 4.55), (x + .75, -1.25, 4.05), (x, -1.25, 4.05), (x, -1.25, 3.80), (x + .75, -1.25, 3.80)]; mesh(v, [(0, 1, 2, 3), (3, 2, 5, 4)], mat("#33483d" if i % 2 else CREAM, .85), False)
        text("FOOD MARKET", 0, -.12, 5.62, .92, mat("#1d2f27", .4))
    else:
        box(0, -.55, 4.42, 8.8, 1.1, .16, mat("#3c4b45", .5), .03); [box(x, -1.0, 4.42, .5, .1, .3, mat("#e9e3d3", .4, emit=.7 if lit else 0), .03) for x in (-3.4, -1.7, 0, 1.7, 3.4)]; text("SUPER MARKET", 0, -.12, 5.62, .86, mat("#e9e3d3", .4, emit=.5 if lit else 0))
    go(f"store_{kind}_{'on' if lit else 'off'}")
def till(open_):
    reset(1300, 1200, 5.2, 90, tgt=(0, 0, 1.7), el=16); lights(1.); m = mat("#8d9a92", .35, coat=.5); d = mat("#3d4a44", .45); a = 0
    V = [(-1.6, -1.2, .95), (1.6, -1.2, .95), (1.6, -1.2, 1.25), (-1.6, -1.2, 1.25), (-1.6, .1, 2.55), (1.6, .1, 2.55), (-1.6, .1, 3.35), (1.6, .1, 3.35), (-1.6, 1.0, 3.35), (1.6, 1.0, 3.35), (-1.6, 1.0, .95), (1.6, 1.0, .95)]
    o = mesh(V, [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 7, 6), (6, 7, 9, 8), (8, 9, 11, 10), (0, 3, 4, 6, 8, 10), (1, 11, 9, 7, 5, 2), (0, 10, 11, 1)], m, False); b = o.modifiers.new("b", "BEVEL"); b.width = .07; b.segments = 4
    box(0, -.02, .48, 3.4, 2.4, .92, d, .05); box(0, .09, 2.98, 2.5, .04, .52, mat("#0e1613", .15, coat=1), .02); text("NO SALE", 0, .06, 2.98, .36, mat(CREAM, .4, emit=.8), "BarlowCondensed-700", ext=.003)
    for r in range(4):
        for c in range(7): u = (r + .5)/4; box(-1.2 + c*.4, -1.2 + 1.3*u - .05, 1.25 + 1.3*u + .06, .26, .24, .12, mat(CREAM if c < 5 else ("#c9b07c" if c == 5 else "#33463c"), .4, coat=.4), .05)
    if open_:
        box(0, -1.75, .30, 3.1, 1.4, .06, mat("#6b5a3d", .7), .01); box(0, -2.46, .5, 3.3, .08, .78, d, .03); [box(x, -1.75, .50, .06, 1.4, .42, mat("#6b5a3d", .7), .01) for x in (-1.55, -.78, 0, .78, 1.55)]; box(0, -2.52, .5, .5, .05, .12, steel(.2), .03)
    else: box(0, -1.25, .48, 3.2, .06, .72, mat("#4b5a53", .4), .03); box(0, -1.30, .48, .5, .06, .12, steel(.2), .03)
    go("till_open" if open_ else "till")
L = os.path.join(os.path.dirname(OUT.rstrip("/")), "lab")
J = dict(coin50=lambda: coin("50", (.70, .71, .69), "coin50"), coin25=lambda: coin("25", (.70, .71, .69), "coin25"), coin10=lambda: coin("10", (.74, .75, .73), "coin10"), coin5=lambda: coin("5", (.60, .60, .57), "coin5"), coin1=lambda: coin("1", (.62, .27, .13), "coin1", "CENT"), pot=pot, lamp=lamp, lamp_on=lambda: lamp(True), glass=glass, can1=lambda: can("can1", L + "/can1.png"), can2=lambda: can("can2", L + "/can2.png"), can3=lambda: can("can3", L + "/can3.png"), milk=lambda: carton("milk", L + "/milk_f.png", L + "/milk_s.png", 1.1, 1.1, 2.0, 30, True), cereal=lambda: carton("cereal", L + "/cer_f.png", L + "/cer_s.png", 1.6, .55, 2.35, 24), soap=lambda: carton("soap", L + "/soap_f.png", L + "/soap_s.png", 1.3, .5, 1.75, -24 + 48), bread=bread, olives=olives, crate=crate, scale=scale, cup=cup, reader=reader, reader_on=lambda: reader(True), bag=bag, till=lambda: till(False), till_open=lambda: till(True), store_a_on=lambda: store("a", 1), store_a_off=lambda: store("a", 0), store_b_on=lambda: store("b", 1), store_b_off=lambda: store("b", 0))
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[2:]: J[n]()
