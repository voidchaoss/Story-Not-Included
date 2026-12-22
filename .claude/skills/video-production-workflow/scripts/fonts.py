"""Get free fonts (Google Fonts, open licences) for a film: python fonts.py PROJECT "Abril Fatface" "Inter Tight:700" "Playfair Display:600i"
Saves <Name>-<weight>[i].ttf plus the licence in PROJECT/fonts. Use the printed name in TYPE. Variable fonts are frozen at one weight."""
import io, os, re, sys
import requests
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
RAW = "https://raw.githubusercontent.com/google/fonts/main/"
if len(sys.argv) < 3: sys.exit(__doc__)
out = os.path.join(sys.argv[1], "fonts"); os.makedirs(out, exist_ok=True)
for want in sys.argv[2:]:
    name, _, w = want.partition(":"); it = w.endswith("i"); wt = int(w.rstrip("i") or 400); slug = re.sub(r"[^a-z0-9]", "", name.lower())
    d, meta = next(((d, r.text) for d in ("ofl", "apache", "ufl") for r in [requests.get(f"{RAW}{d}/{slug}/METADATA.pb", timeout=30)] if r.ok), (None, None))
    if not d: print(f"'{name}' is not in Google Fonts"); continue
    F = [dict(re.findall(r'(\w+): "?([^"\n]+)"?', b)) for b in re.findall(r"fonts \{(.*?)\n\}", meta, re.S)]; F = [f for f in F if (f.get("style") == "italic") == it] or F; f = min(F, key=lambda f: ("[" not in f["filename"]) * abs(int(f.get("weight", 400)) - wt))
    t = TTFont(io.BytesIO(requests.get(RAW + f"{d}/{slug}/" + f["filename"].replace("[", "%5B").replace("]", "%5D"), timeout=60).content)); tag = f"{re.sub(r'[^A-Za-z0-9]', '', name)}-{wt}{'i' if it else ''}"
    if "fvar" in t: ax = {a.axisTag: (min(max(wt, a.minValue), a.maxValue) if a.axisTag == "wght" else a.defaultValue) for a in t["fvar"].axes}; t = instantiateVariableFont(t, ax)
    t.save(f"{out}/{tag}.ttf"); lic = {"ofl": "OFL.txt", "apache": "LICENSE.txt", "ufl": "LICENCE.txt"}[d]; r = requests.get(f"{RAW}{d}/{slug}/{lic}", timeout=30); r.ok and open(f"{out}/{tag}-{lic}", "w").write(r.text); print(tag, "saved,", {"ofl": "SIL Open Font License", "apache": "Apache 2.0", "ufl": "Ubuntu Font Licence"}[d])
