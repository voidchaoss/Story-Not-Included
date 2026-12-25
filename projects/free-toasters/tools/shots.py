"""Write shots.md: which real picture stands in which scene, with its source and licence. Run: python tools/shots.py (from the project folder)"""
import collections, json, os, re, sys
SK = os.path.abspath("../../.claude/skills/video-production-workflow/scripts"); sys.path[:0] = [SK, SK + "/engine"]
import audit
m, kit, words, pics = audit.watch("."); C = json.load(open("assets/raw/credits.json")); O = json.load(open("assets/pictures.json")); cuts = [0, *m.CUTS, m.DUR]
def src(name):
    path = str(kit._SPEC[name][0] or "") if name in kit._SPEC else ""
    return next((v for k, v in O.items() if path and path in (k, os.path.splitext(k)[0])), None)
def scene_type(a, b): return [w for (w, r), L in sorted(words.items(), key=lambda q: q[1][0][0]) if a + .3 <= L[0][0] < b - .2 and not re.fullmatch(r"\$[\d,]+", w)]
rows = []; used = collections.OrderedDict()
for n, (a, b) in enumerate(zip(cuts, cuts[1:]), 1):
    P = []
    for k, L in pics.items():
        ar = [q[2] for q in L if a + .6 < q[0] < b - .5 and q[1] > .1]; o = src(k)
        if ar and max(ar) > .004 and o and o.get("from") and o["kind"] in ("photo", "scan"): P.append((max(ar), k, o)); [used.setdefault(f, set()).add(n) for f in o["from"]]
    P.sort(key=lambda q: -q[0]); rows.append((n, a, b, P, scene_type(a, b)))
out = ["# Shots: every picture in the film and where it comes from", "", "Made from the film itself by `tools/shots.py`. The motion of each scene is in `storyboard.md`.", "", "| Scene | Time | Pictures, largest first | Words on screen |", "|---|---|---|---|"]
for n, a, b, P, W in rows: out.append(f"| {n} | {a:.1f} to {b:.1f} | {', '.join(dict.fromkeys(re.sub(r'(_mid|_front|_back)$', '', k) for _, k, _ in P))} | {' / '.join(W)} |")
out += ["", "## Sources", "", "| Source | Title | By | Licence | Scenes |", "|---|---|---|---|---|"]
clean = lambda s, n=90: " ".join(str(s or "").replace("|", "/").split())[:n]
for f, s in used.items(): c = C[f]; out.append(f"| [{clean(c['id'])}]({c['page']}) | {clean(c['title'])} | {clean(c['by'], 40)} | {clean(c['rights'].split(' (http')[0], 60)} | {', '.join(map(str, sorted(s)))} |")
open("shots.md", "w").write("\n".join(out) + "\n"); print(len(rows), "scenes,", len(used), "sources"); print("not used:", [f for f in C if f not in used])
