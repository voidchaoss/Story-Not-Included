"""Search free picture archives and download originals, with their rights, straight from the sources.

  python images.py search "lighthouse keeper" [--in nasa,loc,met,commons] [--max 8]
  python images.py get loc:2016795345 nasa:as11-40-5874 --out PROJECT/assets/raw      saves the pictures and adds them to credits.json
  python images.py sheet PROJECT/assets/raw --out sheet.jpg                            all downloaded pictures on one page, to look at
  python images.py credits PROJECT/assets/raw --out CREDITS.md

Rights shown are what the archive states. 'CHECK' means: open the page and read the rights before using it. A source that does not
answer is reported, so a blocked network is never mistaken for 'no pictures exist'."""
import argparse, glob, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests
S = requests.Session(); S.headers["User-Agent"] = "video-research-tool/1.0"
def ask(url, **k):
    for i in range(3):
        r = S.get(url, params=k or None, timeout=30)
        if r.status_code != 429: break
        time.sleep(4 * (i + 1))
    r.raise_for_status(); return r.json()
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(s or ""))).strip()

def nasa_item(d): return dict(id="nasa:" + d["nasa_id"], title=(clean(d.get("title")) + ": " + clean(d.get("description")))[:260], date=(d.get("date_created") or "")[:10], by=clean(d.get("photographer") or d.get("secondary_creator") or d.get("center") or "NASA"), rights="NASA, usually public domain. CHECK for a named copyright holder, logos and recognisable people", page=f"https://images.nasa.gov/details/{d['nasa_id']}")
def nasa(q, n): return [nasa_item(x["data"][0]) for x in ask("https://images-api.nasa.gov/search", q=q, media_type="image")["collection"]["items"][:n]]
def nasa_get(i):
    u = [x["href"] for x in ask(f"https://images-api.nasa.gov/asset/{i}")["collection"]["items"]]; best = next((x for t in ("~orig.", "~large.", "~medium.") for x in u if t in x and x.lower().endswith((".jpg", ".jpeg", ".png"))), None); d = ask("https://images-api.nasa.gov/search", nasa_id=i)["collection"]["items"][0]["data"][0]; return best.replace("http://", "https://"), nasa_item(d)
def names(v): return clean(", ".join(str(y) for x in (v if isinstance(v, list) else [v]) if x for y in (x.keys() if isinstance(x, dict) else [x])))
def loc_item(x):
    i = x["id"].rstrip("/").split("/")[-1]; r = names(x.get("rights_information") or x.get("rights")); adv = names(x.get("rights_advisory")); return dict(id="loc:" + i, title=clean(x.get("title"))[:260], date=names(x.get("date")), by=names(x.get("contributor") or x.get("contributors") or x.get("contributor_names"))[:90], rights=(adv if adv == r else adv + " " + r).strip()[:300] or "CHECK the rights line on the page", page=f"https://www.loc.gov/item/{i}/")
def loc(q, n): return [loc_item(x) for x in ask("https://www.loc.gov/photos/", q=q, fo="json", c=max(n * 2, 10), fa="online-format:image")["results"] if "/item/" in x.get("id", "")][:n]
def loc_get(i):
    j = ask(f"https://www.loc.gov/item/{i}/", fo="json"); F = [f for r in j.get("resources", []) for g in r.get("files", []) for f in (g if isinstance(g, list) else [g]) if str(f.get("mimetype", "")).startswith("image/") and "gif" not in f["mimetype"]]; T = [f for f in F if f["mimetype"] == "image/tiff"]; J = [f for f in F if f["mimetype"] != "image/tiff"]; big = lambda f: int(f.get("width") or 0) * int(f.get("height") or 0)
    f = max(J, key=big) if J and (big(max(J, key=big)) > 3e6 or not T) else max(T, key=big); d = loc_item({**j["item"], "id": i}); return f["url"], d
def met_item(d): return dict(id=f"met:{d['objectID']}", title=clean(d["title"]), date=clean(d.get("objectDate")), by=clean(d.get("artistDisplayName")) or "Unknown", rights="CC0" if d.get("isPublicDomain") else "NOT FREE", page=d.get("objectURL", ""))
def met(q, n):
    ids = (ask("https://collectionapi.metmuseum.org/public/collection/v1.1/search", q=q, hasImages="true", limit=n * 3).get("objectIDs") or [])[:n * 3]
    def one(i):
        try: return ask(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}")
        except requests.HTTPError: return {}                                       # some listed objects no longer have a page
    with ThreadPoolExecutor(6) as ex: D = list(ex.map(one, ids))
    return [met_item(d) for d in D if d.get("isPublicDomain") and d.get("primaryImage")][:n]
def met_get(i): d = ask(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}"); return d["primaryImage"], met_item(d)
def com_item(p): m = p["imageinfo"][0]["extmetadata"]; g = lambda k: clean(m.get(k, {}).get("value")); return dict(id=f"commons:{p['pageid']}", title=clean(p["title"][5:]), date=g("DateTimeOriginal")[:30], by=g("Artist")[:90], rights=g("LicenseShortName") + (" (credit required)" if g("AttributionRequired") == "true" else ""), page=p["imageinfo"][0]["descriptionurl"])
def com(**k): return ask("https://commons.wikimedia.org/w/api.php", action="query", format="json", prop="imageinfo", iiprop="url|extmetadata|size", **k)["query"]["pages"].values()
def commons(q, n): return [com_item(p) for p in com(generator="search", gsrnamespace=6, gsrsearch=q + " filetype:bitmap", gsrlimit=n)]
def commons_get(i): p = next(iter(com(pageids=i))); return p["imageinfo"][0]["url"], com_item(p)
SRC = dict(nasa=(nasa, nasa_get), loc=(loc, loc_get), met=(met, met_get), commons=(commons, commons_get))

def why(e): t = str(e); return "blocked by this machine's network settings" if any(w in t for w in ("Tunnel", "ProxyError", "403")) else t[:140]
def search(o):
    def one(s):
        try: return s, SRC[s][0](" ".join(o.what), o.max), None
        except Exception as e: return s, [], why(e)
    with ThreadPoolExecutor(4) as ex:
        for s, R, e in ex.map(one, getattr(o, "in").split(",")):
            print(f"== {s}: " + (f"no answer ({e})" if e else f"{len(R)} shown")); [print(f"{r['id']}\n    {r['title'][:170]} | {r['date']} | {r['by'][:60]}\n    {r['rights'][:150]} | {r['page']}") for r in R]
def get(o):
    os.makedirs(o.out, exist_ok=True); p = f"{o.out}/credits.json"; C = json.load(open(p)) if os.path.exists(p) else {}
    for w in o.what:
        s, i = w.split(":", 1)
        try:
            u, d = SRC[s][1](i)
            if d["rights"] == "NOT FREE": print("SKIPPED, not free:", w); continue
            r = S.get(u, timeout=180); r.raise_for_status(); f = re.sub(r"[^\w.-]+", "_", w) + os.path.splitext(u.split("?")[0])[1].lower(); open(f"{o.out}/{f}", "wb").write(r.content); C[f] = {**d, "file": u}; print(f"{o.out}/{f} {len(r.content) / 1e6:.1f} MB | {d['rights'][:100]}")
        except Exception as e: print("FAILED", w, why(e))
    json.dump(C, open(p, "w"), indent=1, ensure_ascii=False)
def sheet(o):
    import cv2, numpy as np
    T = []
    for f in sorted(x for x in glob.glob(o.what[0] + "/*") if x.lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"))):
        im = cv2.imread(f); 
        if im is None: print("cannot read", f); continue
        k = min(380 / im.shape[1], 300 / im.shape[0]); q = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.full((340, 400, 3), 40, "u1"); c[8:8 + q.shape[0], 10:10 + q.shape[1]] = q; cv2.putText(c, f"{os.path.basename(f)[:40]} {im.shape[1]}x{im.shape[0]}", (8, 330), 0, .4, (255, 255, 255), 1, 16); T.append(c)
    if not T: sys.exit("No pictures there"); 
    T += [np.zeros_like(T[0])] * (-len(T) % 4); cv2.imwrite(o.out, np.vstack([np.hstack(T[i:i + 4]) for i in range(0, len(T), 4)])); print(o.out)
def credits(o):
    C = json.load(open(o.what[0] + "/credits.json")); open(o.out, "w").write("# Picture credits\n\n| File | Picture | By | Date | Rights |\n|---|---|---|---|---|\n" + "".join(f"| `{f}` | [{c['title'].replace('|', '/')}]({c['page']}) | {c['by']} | {c['date']} | {c['rights']} |\n" for f, c in C.items())); print(len(C), "pictures credited in", o.out)
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("do", choices=["search", "get", "sheet", "credits"]); p.add_argument("what", nargs="+"); p.add_argument("--in", default="nasa,loc,met,commons"); p.add_argument("--max", type=int, default=8); p.add_argument("--out", default="assets/raw"); o = p.parse_args(); globals()[o.do](o)
