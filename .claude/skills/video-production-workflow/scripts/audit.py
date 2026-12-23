"""Check a film against the user's two standing rules: the reference typography, and real, licensed pictures.

  python audit.py PROJECT              read the whole film in seconds, without rendering it
  python audit.py PROJECT --list       also every line of type and every picture, with sizes and times

It fails when
  type      a font, colour or letter comes from outside the reference (references/typography.md)
  origin    a picture in the film has no recorded origin, or its licence is not verified for commercial use
  made      something was rendered or drawn although nobody searched properly for a real one (references/images.md 4)
render.py runs it before every preview and refuses the final render while it fails. Fix the film, not this file."""
import argparse, collections, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "engine")]
import numpy as np
import rights
STEP = .1; ALLOWED = ("anton", "voiceserif", "intertight", "robotomono")
CAP = dict(hero=.86, voice=.71, info=.73, mono=.71)

def watch(root):
    """Play the film with drawing switched off and write down which words and pictures it would show, when, and how large."""
    import render, kit, stage, cv2
    real = kit.load
    def light(p):                                                      # only the shape of a picture matters here
        a = real(p); k = min(1, 64 / max(a.shape[:2])); return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    kit.load = light; m, kit = render.film(root, 1080); kit._SPEC.update({k: (*v[:3], 0, *v[4:]) for k, v in kit._SPEC.items()}); S = stage.Stage(kit.W, kit.H); W, H = kit.W, kit.H; now = {}; words, pics = collections.defaultdict(list), collections.defaultdict(list)
    def add(tex, P, uv, tri, op=1., tint=(1, 1, 1), blur=0., dof=True, **k):
        if op <= .02: return
        x, y, w, d = S.project(P); ok = w > 0
        if not ok.any(): return
        x, y = x[ok], y[ok]; b = (x.min(), y.min(), x.max(), y.max()); soft = float(np.hypot(S.coc(float(np.median(d))) if dof else 0, blur)); now["draw"].append((id(tex), op, b, tuple(tint), soft))
    S.add = add; word, quad, ribbon = stage.Stage.word, stage.Stage.quad, stage.Stage.ribbon
    def w_(s, wd, *a, **k):
        keep, now["draw"] = now["draw"], []; k.pop("shadow", None); word(s, wd, *a, **k); D, now["draw"] = now["draw"], keep
        if D: words[getattr(wd, "txt", "?"), getattr(wd, "role", None)].append((now["t"], min(q[1] for q in D), max(q[4] for q in D), min(q[2][0] for q in D), min(q[2][1] for q in D), max(q[2][2] for q in D), max(q[2][3] for q in D), wd.em * S.F / max(.3, S.C[2] - (a[2] if len(a) > 2 else k.get("z", 0))), D[0][3], len(D), float(S.project(np.array([[a[0], a[1], a[2] if len(a) > 2 else k.get("z", 0)]]))[1][0])))
    def q_(f):
        def g(s, tex, *a, **k): k.pop("shadow", None); n = len(now["draw"]); r = f(s, tex, *a, **k); [pics[id(tex)].append((now["t"], d[1], max(0, min(W, d[2][2]) - max(0, d[2][0])) * max(0, min(H, d[2][3]) - max(0, d[2][1])) / (W * H))) for d in now["draw"][n:]]; return r
        return g
    stage.Stage.word, stage.Stage.quad, stage.Stage.ribbon = w_, q_(quad), q_(ribbon)
    for t in np.arange(0, m.DUR, STEP): now.update(t=float(t), draw=[]); S.reset(); m.scene(S, float(t))
    name = {id(v): k for k, v in kit._TX.items()}; return m, kit, words, {name[i]: L for i, L in pics.items() if i in name}

def type_rules(root, kit, words, show):
    bad, note = [], []; inks = {k: np.array(kit.hexc(v)) for k, v in kit.INKS.items()}; lines = []
    for (txt, role), L in words.items():
        if role is None: bad.append(f"type '{txt}' was not made with line(), text() or label()"); continue
        full = max(q[9] for q in L); on = [q for q in L if q[1] > .97 and q[9] == full]; sharp = [q for q in on if q[2] < 4] or on; first = L[0][0]
        if not on: note.append(f"'{txt}' ({first:.1f} s) never stands complete on screen"); continue
        q = sharp[len(sharp) // 2]; pad = .3 * q[7]; x0, x1 = q[3] + pad, q[5] - pad; cap = q[7] * CAP[role]; held = len(sharp) * STEP; need = .35 + .12 * len(txt.split()); out = x0 < 0 or x1 > kit.W
        c = np.array(q[8]); near = min(inks, key=lambda k: np.abs(inks[k] / (inks[k].max() + 1e-6) - c / (c.max() + 1e-6)).sum() + (3 if (inks[k].max() < .05) != (c.max() < .05) else 0)); off = np.abs(inks[near] / (inks[near].max() + 1e-6) - c / (c.max() + 1e-6)).max()
        if off > .12 and near != "ink": bad.append(f"'{txt}' ({first:.1f} s) has a colour outside the reference: only cream, ink and red")
        if cap < 44: note.append(f"'{txt}' ({first:.1f} s) is small: capitals {cap:.0f} px of 1080, the reference starts at 55")
        if held < need: note.append(f"'{txt}' ({first:.1f} s) is sharp for only {held:.1f} s")
        if out and role != "voice": note.append(f"'{txt}' ({q[0]:.1f} s) runs past the side of the frame")
        lines.append((first, txt, role, near, cap, (x1 - x0) / kit.W * 100, held))
    for (v, r), L in words.items():                                       # a feeling word under a big word may cover its foot, not its middle
        if r != "voice": continue
        for (h, r2), M in words.items():
            if r2 != "hero": continue
            deep = [((g[10] - (q[10] - .53 * q[7])) / (.86 * g[7]), q[0]) for q in L if q[1] > .97 and q[2] < 4 for g in M if g[0] == q[0] and 0 < g[4] and g[10] < kit.H and 0 < q[4] and q[10] < kit.H and g[1] > .97 and g[2] < 4 and min(q[5], g[5]) > max(q[3], g[3]) and q[10] > g[10] - .86 * g[7]]
            deep = sorted(d for d in deep if d[0] > .25)                     # .4 s of it: words that only pass each other in a transition do not count
            if len(deep) * STEP >= .4: d, at = deep[len(deep) // 2]; note.append(f"'{v}' covers '{h}' ({at:.1f} s): its small letters reach {d * 100:.0f}% up the big word, the reference stops at 20%")
    fonts = [f for e in ("ttf", "otf", "woff", "woff2", "ttc") for f in glob.glob(f"{root}/**/*.{e}", recursive=True)]
    for f in fonts:
        if not os.path.basename(f).lower().replace("-", "").startswith(ALLOWED): bad.append(f"font file from outside the reference: {os.path.relpath(f, root)}")
    for f in glob.glob(f"{root}/**/*.py", recursive=True):
        if ".render" in f: continue
        s = open(f, errors="ignore").read(); n = os.path.relpath(f, root)
        for q in re.findall(r"""["'/]([\w .-]+)\.(?:ttf|otf|ttc|woff2?)["']""", s): q.lower().replace("-", "").replace(" ", "").startswith(ALLOWED) or bad.append(f"{n} loads the font {q}")
        if re.search(r"cv2\.putText|load_default\(|font-family|fontfamily|font\.family", s): bad.append(f"{n} writes with a system font: use line(), text() or label()")
    if show: print("\nTYPE   from   text                         role   colour  capitals  width  sharp for"); [print(f"     {a:6.1f}   {b[:28]:28s} {c:6s} {d:6s} {e:5.0f} px  {f:4.0f}%  {g:5.1f} s") for a, b, c, d, e, f, g in sorted(lines)]
    print(f"\nType: {len(lines)} lines, " + ", ".join(f"{n} {r}" for r, n in collections.Counter(q[2] for q in lines).items())); return bad, note

def picture_rules(root, kit, pics, show):
    bad, note, rows = [], [], []; A = os.path.join(root, "assets"); L = rights.ledger(root); C = rights.credits(root); log = rights.searches(root); area = collections.Counter()
    for n, D in sorted(pics.items(), key=lambda q: q[1][0][0]):
        base = n; spec = kit._SPEC.get(base); D = [d for d in D if d[1] > .08 and d[2] > .0004]
        if not D or not spec: continue
        if spec[0] is None: kind, src = ("mark" if base in kit._MARK else "made"), []; key = base; e = L.get(key, {})
        else:
            f = next((q for x in ("", ".webp", ".png", ".jpg", ".jpeg", ".tif", ".tiff") for q in [os.path.join(A, spec[0] + x)] if os.path.isfile(q)), spec[0]); key = os.path.relpath(f, A); e = L.get(key) or L.get(os.path.splitext(key)[0]) or ({"kind": C[os.path.basename(key)].get("kind", "photo"), "from": [os.path.basename(key)]} if os.path.basename(key) in C else None)
            if e and key not in L and os.path.splitext(key)[0] not in L: rights.record(root, key, **e)      # a download shown as it is: write it down for the credits
            if e is None: bad.append(f"{key}: no recorded origin. Cut it with cutout.py, or: images.py origin {root} {key} --from RAW"); kind, src = "unknown", []
            else: kind, src = e.get("kind", "photo"), e.get("from", [])
        for r in src:
            c = C.get(os.path.basename(r))
            if not c: bad.append(f"{key}: comes from {r}, which has no entry in credits.json"); continue
            v, why = rights.verdict(c)
            if v == "no": bad.append(f"{key}: licence does not allow this use ({c.get('rights', '')[:70]}: {why})")
            elif v == "check" or not c.get("verified"): bad.append(f"{key}: licence of {os.path.basename(r)} is not verified ({c.get('rights', 'nothing recorded')[:60]}). Run images.py verify {root}")
        if kind not in ("made", "mark", "unknown") and not src: bad.append(f"{key}: recorded as a {kind}, but without the file it came from")
        if kind == "made":
            q = log.get(e.get("shot", ""), {}); n_q, n_s = len(q.get("queries", [])), len(q.get("answered", [])); lack = []
            if not e.get("why"): lack.append("no reason recorded")
            if n_q < rights.MIN_QUERIES or n_s < rights.MIN_SOURCES: lack.append(f"searched with {n_q} wordings in {n_s} libraries that answered, at least {rights.MIN_QUERIES} and {rights.MIN_SOURCES} are due")
            if lack and not e.get("approved"): bad.append(f"{key}: made, not real: " + ", ".join(lack))
        s = sum(d[2] for d in D) * STEP; area[kind] += 0 if kind == "mark" else s; rows.append((D[0][0], key, kind, len({d[0] for d in D}) * STEP, max(d[2] for d in D) * 100, e.get("why", "") if e else ""))
    if show: print("\nPICTURES from   file                             kind     on screen  largest"); [print(f"       {a:6.1f}   {b[:32]:32s} {c:8s} {d:6.1f} s  {f:5.0f}%  {g[:60]}") for a, b, c, d, f, g in rows]
    if any(r[2] == "made" for r in rows): print("Not real, so name them to the user at the preview: " + ", ".join(f"{r[1]} ({r[5] or 'no reason yet'})" for r in rows if r[2] == "made"))
    n = collections.Counter(r[2] for r in rows); T = sum(area.values()) or 1; real = sum(v for k, v in area.items() if k not in ("made", "unknown")) / T * 100
    print("Pictures: " + (", ".join(f"{v} {k}" for k, v in n.items()) or "none") + f" | {real:.0f}% of the picture area over time is real")
    if area["art"] > .1 * T: note.append(f"{area['art'] / T * 100:.0f}% of the picture area is paintings or drawings. Right only if the artwork is the subject or no photograph can exist")
    if not area: note.append("no pictures at all")
    elif real < 90: note.append(f"only {real:.0f}% of what is shown is real. The aim is above 90: search again for the largest made ones")
    return bad, note

def audit(root, show=False):
    m, kit, words, pics = watch(root); a, b = type_rules(root, kit, words, show); c, d = picture_rules(root, kit, pics, show); bad = list(dict.fromkeys(a + c)); note = list(dict.fromkeys(b + d))
    if note: print("Look at:"); [print("  -", x) for x in note]
    print("\nFAILS THE USER'S RULES:" if bad else "\nPasses: reference typography, every picture licensed and recorded."); [print("  x", x) for x in bad]; return not bad
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("project"); p.add_argument("--list", action="store_true"); o = p.parse_args(); sys.exit(0 if audit(o.project, o.list) else 1)
