"""What may be used, and the records that prove it. Shared by images.py, cutout.py and audit.py.

In a project:  assets/**/credits.json   every downloaded picture: title, maker, licence, page, and how the licence was verified
               assets/pictures.json     every picture used in the film: which downloaded file it was cut from, or why it had to be made
               assets/searches.json     what was searched for each shot, and which libraries answered"""
import contextlib, fcntl, glob, json, os, re, time
MIN_QUERIES, MIN_SOURCES = 5, 5             # how hard to search before anything may be rendered or drawn instead
KINDS = ("photo", "scan", "footage", "art", "made")
NO = [(r"non.?commercial|\bNC\b", "no commercial use"), (r"no.?deriv|\bND\b", "no changes allowed, and a cutout is a change"), (r"share.?alike|\bSA\b", "share-alike: the whole film would have to carry the same licence"), (r"editorial|all rights reserved|in copyright|NOT FREE|fair use|\bGFDL\b", "not free for this use")]
UNSURE = r"\bCHECK\b|(?i:no known|not evaluated|undetermined|usually|\bno restrictions\b|unknown)"
CREDIT = r"\bCC[ -]BY\b|creativecommons\.org/licenses/by/|(?<!no )attribution|open government licen[cs]e"
FREE = r"\bCC0\b|public domain|\bPDM\b|publicdomain/(zero|mark)|united states government work|pexels licen[cs]e|pixabay (content )?licen[cs]e|unsplash licen[cs]e"
UNREAL = r"\bAI[ -]?generated|generative ai|midjourney|stable.?diffusion|dall.?e\b|firefly|3d.?(render|illustration|model)|\brender(ing|ed)?\b|\bvector\b|clip.?art|artist.?s (concept|impression|rendering)|\billustration\b|\bcgi\b"

def verdict(c):
    """-> ("free" | "credit" | "check" | "no", reason). A verified entry counts by what the check at the source found."""
    r = c.get("rights") or ""; v = c.get("verified") or {}
    for q, why in NO:
        if re.search(q, r, re.I if len(q) > 8 else 0): return "no", why
    if v.get("basis"): return ("credit" if re.search(CREDIT, r, re.I) else "free"), v["basis"]
    if re.search(UNSURE, r): return "check", "the archive does not give a licence, find the ground for free use"
    if re.search(CREDIT, r, re.I): return "credit", "name the maker and the licence in the description"
    if re.search(FREE, r, re.I): return "free", "stated by the source"
    return "check", "no licence recognised"
def unreal(c): m = re.search(UNREAL, f"{c.get('title', '')} {c.get('tags', '')}", re.I); return m[0] if m else None

def _read(p): return json.load(open(p)) if os.path.exists(p) else {}
def _write(p, d): os.makedirs(os.path.dirname(p), exist_ok=True); q = p + ".part"; json.dump(d, open(q, "w"), indent=1, ensure_ascii=False); os.replace(q, p)
@contextlib.contextmanager
def alone(root):
    """Several searches and cutouts may run at once: one at a time writes."""
    os.makedirs(f"{root}/assets", exist_ok=True)
    with open(f"{root}/assets/.lock", "w") as f: fcntl.flock(f, fcntl.LOCK_EX); yield
def credit_files(root): return sorted(glob.glob(f"{root}/assets/**/credits.json", recursive=True))
def credits(root):
    C = {}; [C.update(_read(f)) for f in credit_files(root)]; return C
def ledger(root): return _read(f"{root}/assets/pictures.json")
def searches(root): return _read(f"{root}/assets/searches.json")
def record(root, key, **e):
    with alone(root): return _record(root, key, e)
def _record(root, key, e):
    d = ledger(root); key = re.sub(r"^assets/", "", key); key = key if os.path.splitext(key)[1] else next((key + x for x in (".webp", ".png", ".jpg", ".jpeg", ".tif") if os.path.exists(f"{root}/assets/{key}{x}")), key); d[key] = e; _write(f"{root}/assets/pictures.json", d); return key
def log(root, *a):
    with alone(root): return _log(root, *a)
def _log(root, shot, query, answered, silent, hits):
    d = searches(root); e = d.setdefault(shot, dict(queries=[], answered=[], silent={}, hits=0)); q = " ".join(query.lower().split()); q in e["queries"] or e["queries"].append(q); e["answered"] = sorted({*e["answered"], *answered}); e["silent"].update(silent); [e["silent"].pop(s, None) for s in answered]; e["hits"] += hits; e["last"] = time.strftime("%Y-%m-%d"); _write(f"{root}/assets/searches.json", d); return e
def project_of(path):
    """The project folder a file lies in: the parent of its assets/ folder."""
    p = os.path.abspath(path)
    while p != os.path.dirname(p):
        if os.path.basename(p) == "assets": return os.path.dirname(p)
        p = os.path.dirname(p)
