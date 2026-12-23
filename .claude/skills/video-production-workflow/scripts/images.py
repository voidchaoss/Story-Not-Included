"""Find real, licensed photographs, download the originals, and prove that they may be used.

  python images.py index                                     once per machine: what the Flickr and Smithsonian pictures show (setup.sh does this)
  python images.py search "supermarket checkout" --project P --shot "shopper at the till" --sheet hits.jpg [--in loc,flickr] [--max 8]
  python images.py get loc:2017657526 loc:afc1991022_01035@30 flickr:24197167113 --out P/assets/raw    (@30: picture 30 of a roll) originals plus credits.json
  python images.py sheet P/assets/raw --out sheet.jpg                                all of them on one page, to look at
  python images.py verify P                                                          reads each licence again at its source and records it
  python images.py verify P loc_2017657526.tif --basis "..." --page URL              when a person has to read the rights: what you found, and where
  python images.py origin P cut/clerk --from loc_2017657526.tif [--kind scan]        for pictures not cut with cutout.py (which records this itself)
  python images.py made P cut/core --shot "core memory" --how "3D render" --why "no photograph shows the wiring from this side"
  python images.py credits P --out P/CREDITS.md                                      credit list, with the lines that must go into the description

LIBRARIES  Without a key: flickr (10 million photographs without copyright, everyday life of today above all, up to 1024 px), loc and commons (history, places,
           people), nasa, met and smithsonian (objects), wellcome (medicine, science, trades), europeana (Europe's archives)
           With a free key, set by the user in the environment's settings: pexels (PEXELS_API_KEY), pixabay (PIXABAY_API_KEY), unsplash (UNSPLASH_ACCESS_KEY): stock photography in full size
           Only when named with --in: openverse (800 million pictures, credit often due, but only 10 searches a day). Keep it for the hardest shots
Use two to four plain words. The libraries match words, not meaning: try the thing, the action, the place, the period and other names for it.
Every search with --project and --shot is written down: audit.py lets something be rendered or drawn only after a real search for that shot.
A library that is blocked or has no key says so, so a closed door is never mistaken for 'no picture exists'."""
import argparse, glob, io, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import requests
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import rights
S = requests.Session(); S.headers["User-Agent"] = "video-research-tool/1.0"
class NoKey(Exception): pass
class Busy(Exception): pass
def ask(link, head=None, /, **k):
    left = 66                                                                      # seconds it may wait for a library in all
    while True:
        r = S.get(link, params=k or None, headers=head, timeout=30)
        if r.status_code != 429: break
        wait = r.headers.get("retry-after", ""); wait = int(wait) if wait.isdigit() else 8; left -= wait
        if left < 0 and wait <= 65: raise Busy("too many questions from this network, ask it again later")
        if wait > 65: raise Busy(f"its limit is used up, open again in {wait // 3600} h {wait % 3600 // 60} min")
        time.sleep(wait)
    r.raise_for_status(); j = r.json()
    if isinstance(j, dict) and "too-busy" in str(j.get("error")): raise Busy("overloaded right now, ask it again in a minute")
    return j
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(s or ""))).strip()
def names(v): return clean(", ".join(str(y) for x in (v if isinstance(v, list) else [v]) if x for y in (x.keys() if isinstance(x, dict) else [x])))
FLREPO, FLINDEX = "CaptionEmporium/flickr-megalith-10m-internvl2-multi-caption", os.environ.get("PHOTO_INDEX", os.path.join(os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")), "flickr-index"))
OLD = lambda: time.gmtime().tm_year - 96                                          # published in this year or before: out of copyright in the USA (95 years)
def year(s): m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", str(s)[::1]); return int(m[1]) if m else None

# Each library: search(q, n) -> items, get(id) -> (file url, item). The item always comes from the source itself, so get() also serves verify.
def nasa_item(d):
    t = clean(d.get("title")) + ": " + clean(d.get("description")); by = clean(d.get("photographer") or d.get("secondary_creator") or "NASA " + str(d.get("center", ""))); own = not re.search(r"copyright|©|courtesy|\bESA\b|SpaceX|Boeing|Lockheed|Northrop|university|institute", t + by, re.I)
    return dict(id="nasa:" + d["nasa_id"], title=t[:260], date=(d.get("date_created") or "")[:10], by=by, rights="Public domain (NASA, US government work)" if own else "CHECK: NASA page names someone else, read who owns it", page=f"https://images.nasa.gov/details/{d['nasa_id']}", tags=names(d.get("keywords"))[:200], kind="photo")
def nasa_seen(x): return {**nasa_item(x["data"][0]), "thumb": next((l["href"] for l in x.get("links", []) if l.get("render") == "image"), "")}
def nasa(q, n): return [nasa_seen(x) for x in ask("https://images-api.nasa.gov/search", q=q, media_type="image")["collection"]["items"][:n]]
def nasa_get(i):
    u = [x["href"] for x in ask(f"https://images-api.nasa.gov/asset/{i}")["collection"]["items"]]; best = next((x for t in ("~orig.", "~large.", "~medium.") for x in u if t in x and x.lower().endswith((".jpg", ".jpeg", ".png"))), None); d = ask("https://images-api.nasa.gov/search", nasa_id=i)["collection"]["items"][0]["data"][0]; return best.replace("http://", "https://"), nasa_item(d)

GIFTS = [(r"Farm Security|Office of War Information", "US government work (Farm Security Administration / Office of War Information)"), (r"U\.? ?S\.? News (&|and) World Report", "the magazine dedicated its rights in its staff's photographs to the public when it gave them to the Library"), (r"Highsmith", "Carol M. Highsmith placed her photographs in the public domain")]
def loc_item(x):
    i = x["id"].rstrip("/").split("/")[-1]; r = names(x.get("rights_information") or x.get("rights")); adv = names(x.get("rights_advisory")); r = (adv if adv == r else adv + " " + r).strip()[:300]; date = names(x.get("date")); y = year(date); f = names(x.get("original_format")) + names(x.get("medium")) + names(x.get("genre"))
    home = r + names(x.get("source_collection")) + names(x.get("notes")); ground = next((g for k, g in GIFTS if re.search(k, home, re.I)), None) or (f"made in {y}, more than 95 years ago" if y and y <= OLD() else None)
    d = dict(id="loc:" + i, title=clean(x.get("title"))[:260], date=date, by=names(x.get("contributor") or x.get("contributors") or x.get("contributor_names"))[:90], rights=r or "CHECK the rights line on the page", page=f"https://www.loc.gov/item/{i}/", kind="scan" if re.search(r"drawing|poster|lithograph|cartoon|engraving|map|newspaper|label", f, re.I) and not re.search("photograph", f, re.I) else "photo")
    if ground and re.search("no known", r, re.I): d["ground"] = f"Library of Congress knows of no restrictions, and {ground}"
    return d
def loc(q, n): return [{**loc_item(x), "thumb": next((u for u in x.get("image_url", []) if "_150px" not in u), "")} for x in ask("https://www.loc.gov/photos/", q=q, fo="json", c=max(n * 2, 10), fa="online-format:image")["results"] if "/item/" in x.get("id", "")][:n]
def loc_get(i):
    i, _, frame = i.partition("@"); j = ask(f"https://www.loc.gov/item/{i}/", fo="json"); G = [g if isinstance(g, list) else [g] for r in j.get("resources", []) for g in r.get("files", [])]; G = [g for g in G if any(str(f.get("mimetype", "")).startswith("image/") for f in g)]      # one group of files for each frame of a roll or page of an album
    if not G: raise ValueError("the library shows no picture file for this item, only its record")
    if not 1 <= int(frame or 1) <= len(G): raise ValueError(f"this item has {len(G)} pictures, there is no number {frame}")
    if len(G) > 1: print(f"loc:{i} has {len(G)} pictures, this is number {frame or 1}. Others: loc:{i}@2 to @{len(G)}, to be seen on https://www.loc.gov/item/{i}/")
    F = [f for f in G[int(frame or 1) - 1] if str(f.get("mimetype", "")).startswith("image/") and "gif" not in f["mimetype"]]; T = [f for f in F if f["mimetype"] == "image/tiff"]; J = [f for f in F if f["mimetype"] != "image/tiff"]; big = lambda f: int(f.get("width") or 0) * int(f.get("height") or 0)
    ok = [f for f in T if big(f) >= 6e6]; f = max(J, key=big) if J and (big(max(J, key=big)) > 3e6 or not T) else min(ok, key=lambda f: int(f.get("size") or 9e9)) if ok else max(T, key=big); return f["url"], {**loc_item({**j["item"], "id": i}), "id": f"loc:{i}" + (f"@{frame}" if frame else "")}

def met_item(d): return dict(id=f"met:{d['objectID']}", title=clean(d["title"]), date=clean(d.get("objectDate")), by=clean(d.get("artistDisplayName")) or "Unknown", rights="CC0 (Met Open Access)" if d.get("isPublicDomain") else "NOT FREE", page=d.get("objectURL", ""), kind="photo" if re.search("photograph", str(d.get("classification")) + str(d.get("medium")), re.I) else "art" if re.search("painting|drawing|print", str(d.get("classification")), re.I) else "photo")
def met(q, n):
    ids = (ask("https://collectionapi.metmuseum.org/public/collection/v1.1/search", q=q, hasImages="true", limit=n * 3).get("objectIDs") or [])[:n * 3]
    def one(i):
        try: return ask(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}")
        except requests.HTTPError: return {}                                       # some listed objects no longer have a page
    with ThreadPoolExecutor(6) as ex: D = list(ex.map(one, ids))
    return [{**met_item(d), "thumb": d.get("primaryImageSmall")} for d in D if d.get("isPublicDomain") and d.get("primaryImage")][:n]
def met_get(i): d = ask(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}"); return d["primaryImage"], met_item(d)

def com_item(p):
    e = p["imageinfo"][0]; m = e["extmetadata"]; g = lambda k: clean(m.get(k, {}).get("value")); r = g("LicenseShortName"); y = year(g("DateTimeOriginal"))
    d = dict(id=f"commons:{p['pageid']}", title=clean(p["title"][5:]) + ": " + g("ImageDescription")[:140], date=g("DateTimeOriginal")[:30], by=g("Artist")[:90], rights=r + (" (credit required)" if g("AttributionRequired") == "true" else ""), page=e["descriptionurl"], size=f"{e.get('width')}x{e.get('height')}", tags=g("Categories")[:200], kind="photo")
    if g("Restrictions"): d["mind"] = "other restrictions: " + g("Restrictions")
    if re.search("no restrictions", r, re.I) and y and y <= OLD(): d["ground"] = f"no known restrictions, and made in {y}, more than 95 years ago"
    return d
def com(**k): return ask("https://commons.wikimedia.org/w/api.php", action="query", format="json", prop="imageinfo", iiprop="url|extmetadata|size", **k).get("query", {}).get("pages", {}).values()
SHARE = "-haswbstatement:" + "|".join("P275=" + x for x in "Q18199165 Q14946043 Q19068220 Q19113751".split())     # leaves out share-alike 4.0, 3.0, 2.0, 2.5
def commons(q, n):
    try: return commons_ask(q, n, SHARE, n * 3)
    except Busy: return commons_ask(q, n, "", 50)                                # the filter is hard work for a busy server: sort them out here instead
def commons_ask(q, n, sift, get): return [x for x in ({**com_item(p), "thumb": p["imageinfo"][0].get("thumburl")} for p in com(generator="search", gsrnamespace=6, gsrsearch=f"{q} filetype:bitmap {sift}".strip(), gsrlimit=min(50, get), iiurlwidth=500)) if rights.verdict(x)[0] != "no"][:n]
def commons_get(i): p = next(iter(com(pageids=i))); return p["imageinfo"][0]["url"], com_item(p)

OV = "https://api.openverse.org/v1/images/"
def ov_item(d): return dict(id="openverse:" + d["id"], title=clean(d.get("title"))[:260], date="", by=clean(d.get("creator"))[:90], rights={"cc0": "CC0", "pdm": "Public domain mark"}.get(d["license"], f"CC {d['license'].upper()} {d.get('license_version') or ''}".strip()), page=d.get("foreign_landing_url") or "", via=d.get("source"), size=f"{d.get('width')}x{d.get('height')}", tags=", ".join(t["name"] for t in (d.get("tags") or [])[:25]), kind={"illustration": "art", "digitized_artwork": "art"}.get(d.get("category"), "photo"), licence_url=d.get("license_url"))
def openverse(q, n): return [x for x in ({**ov_item(d), "thumb": d.get("thumbnail")} for d in ask(OV, q=q, license="by,cc0,pdm", page_size=min(20, n * 2))["results"]) if x["kind"] == "photo"][:n]
def openverse_get(i): d = ask(f"{OV}{i}/"); return d["url"], ov_item(d)
def openverse_check(d):
    """Openverse only repeats what a site said once. Ask the site where the picture lives."""
    want = re.search(r"/(licenses/by|publicdomain/zero|publicdomain/mark)/", d.get("licence_url") or ""); want = want[1] if want else "?"
    if "flickr.com" in d["page"]: j = ask("https://www.flickr.com/services/oembed/", url=d["page"], format="json"); u = j.get("license_url") or ""; t = f"{j.get('license')} {u}"
    else: r = S.get(d["page"], timeout=30); r.raise_for_status(); L = set(re.findall(r"creativecommons\.org/(licenses/[a-z-]+|publicdomain/\w+)", r.text)); u = "/" + (want if L == {want} else " ".join(sorted(L))) + "/"; t = "the page links to " + (", ".join(sorted(L)) or "no licence")
    return f"{t.strip()[:160]}" if f"/{want}/" in u else None

def si_item(r):
    c = r["content"]; f = c.get("freetext", {}); dn = c["descriptiveNonRepeating"]; M = [m for m in dn.get("online_media", {}).get("media", []) if m.get("type") == "Images"]; cc = [m for m in M if (m.get("usage") or {}).get("access") == "CC0"]; g = lambda k: names([x.get("content") for x in f.get(k, [])])
    return dict(id="smithsonian:" + r["id"], title=clean(r.get("title"))[:260], date=g("date")[:40], by=(g("name") or dn.get("data_source", ""))[:90], rights="CC0 (Smithsonian Open Access)" if cc else "NOT FREE", page=dn.get("record_link") or dn.get("guid", ""), tags=names(c.get("indexedStructured", {}).get("object_type"))[:120], kind="photo", thumb=cc[0].get("thumbnail") if cc else ""), (cc[0] if cc else None)
SIINDEX, SIBASE, UNITS = os.path.join(os.path.dirname(FLINDEX), "smithsonian-index.parquet"), "https://smithsonian-open-access.s3-us-west-2.amazonaws.com/metadata/edan/", "nmah nasm nmaahc npm npg saam chndm nmai fsg hmsg".split()
def si_index(workers=16):
    """The Smithsonian's own open catalogue, its museums of history, flight, design, post, portraits and art: only what is CC0 and has a picture. (Its search service allows 10 questions a day without a key.)"""
    import pyarrow as pa, pyarrow.parquet as pq; from multiprocessing.pool import Pool
    if os.path.exists(SIINDEX): return
    with Pool(min(workers, 4 * (os.cpu_count() or 2))) as p: R = [d for L in p.imap_unordered(si_part, [f"{u}/{i:02x}.txt" for u in UNITS for i in range(256)], chunksize=4) for d in L]
    pq.write_table(pa.Table.from_pylist(R), SIINDEX + ".part", compression="zstd"); os.replace(SIINDEX + ".part", SIINDEX); print("Smithsonian index ready:", len(R), "objects")
def si_part(path):
    out = []
    for k in range(4):
        try: r = S.get(SIBASE + path, timeout=90); break
        except requests.RequestException: time.sleep(2 + k)
    else: raise IOError("Smithsonian catalogue: " + path)
    for l in r.content.split(b"\n") if r.status_code == 200 else []:
        if b'"access":"CC0"' not in l or b'"Images"' not in l: continue
        d, m = si_item(json.loads(l))
        if m: R = {q["label"]: q["url"] for q in m.get("resources", [])}; out.append({**{k: d[k] for k in ("id", "title", "date", "by", "rights", "page", "tags", "kind", "thumb")}, "file": next((R[k] for k in R if "High-resolution JPEG" in k), None) or m.get("content") or "", "say": f" {d['title']} {d['tags']} {names([x.get('content') for x in json.loads(l)['content'].get('freetext', {}).get('notes', [])][:2])}"[:500].lower()})
    return out
def si_rows(where, args, n):
    import duckdb
    if not os.path.exists(SIINDEX): raise NoIndex()
    c = duckdb.connect().execute(f"select * from read_parquet('{SIINDEX}') where {where} limit {n}", args); k = [x[0] for x in c.description]; return [dict(zip(k, r)) for r in c.fetchall()]
def smithsonian(q, n):
    W = stems(q); hit = " + ".join("regexp_matches(say, ?)::int" for _ in W); return si_rows(f"{hit} = {len(W)} order by length(say)", ["\\b" + w for w in W], n)
def smithsonian_get(i): d = si_rows("id = ?", ["smithsonian:" + i], 1)[0]; d.pop("say"); return d.pop("file"), d

WE = "https://api.wellcomecollection.org/catalogue/v2/"
def we_item(d):
    w = d.get("source", d) if d.get("type") == "Image" else d; L = next((x for x in d.get("locations", []) if x.get("license")), {}); t = L.get("license", {}); lab = {"cc-0": "CC0", "pdm": "Public domain mark", "cc-by": "CC BY 4.0"}.get(t.get("id"), t.get("label", "CHECK"))
    return dict(id="wellcome:" + d["id"], title=clean(w.get("title"))[:260], date="", by=names([c["agent"]["label"] for c in w.get("contributors", []) if c.get("agent")])[:90] or clean(L.get("credit")) or "Wellcome Collection", rights=lab, page=f"https://wellcomecollection.org/works/{w.get('id', d['id'])}/images?id={d['id']}", kind="photo"), re.sub(r"/info\.json$", "/full/max/0/default.jpg", L.get("url", ""))
def wellcome(q, n): return [{**x, "thumb": u.replace("/full/max/", "/full/!500,500/")} for x, u in map(we_item, ask(WE + "images", query=q, pageSize=n, **{"locations.license": "cc-by,pdm,cc-0"})["results"])]
def wellcome_get(i): d, u = we_item(ask(WE + f"images/{i}")); return u, d

def key(n):
    if not os.environ.get(n): raise NoKey(n)
    return os.environ[n]
def px_item(d): return dict(id=f"pexels:{d['id']}", title=clean(d.get("alt"))[:260] or "Untitled", date="", by=d.get("photographer", ""), rights="Pexels License", page=d["url"], size=f"{d['width']}x{d['height']}", kind="photo")
def px(p, **k):
    """The key comes from the variable, or the session's network puts it in on the way out."""
    try: return ask("https://api.pexels.com/v1/" + p, {"Authorization": os.environ.get("PEXELS_API_KEY", "added-by-the-network")}, **k)
    except requests.HTTPError as e: raise NoKey("PEXELS_API_KEY") if e.response.status_code == 401 else e
def pexels(q, n): return [{**px_item(d), "thumb": d["src"]["medium"]} for d in px("search", query=q, per_page=n)["photos"]]
def pexels_get(i): d = px(f"photos/{i}"); return d["src"]["original"], px_item(d)
def pb_item(d): return dict(id=f"pixabay:{d['id']}", title=clean(d.get("tags"))[:200], date="", by=d.get("user", ""), rights="NOT FREE: AI-generated" if d.get("isAiGenerated") else "Pixabay Content License", page=d["pageURL"], size=f"{d['imageWidth']}x{d['imageHeight']}", tags=d.get("tags", ""), kind="photo")
def pixabay(q, n): return [x for x in ({**pb_item(d), "thumb": d["webformatURL"]} for d in ask("https://pixabay.com/api/", key=key("PIXABAY_API_KEY"), q=q, image_type="photo", per_page=max(3, n * 2))["hits"]) if "NOT FREE" not in x["rights"]][:n]
def pixabay_get(i): d = ask("https://pixabay.com/api/", key=key("PIXABAY_API_KEY"), id=i)["hits"][0]; return d.get("imageURL") or d["largeImageURL"], pb_item(d)
def un_item(d): return dict(id=f"unsplash:{d['id']}", title=clean(d.get("description") or d.get("alt_description"))[:260], date=(d.get("created_at") or "")[:10], by=d["user"]["name"], rights="NOT FREE: Unsplash+ needs a subscription" if d.get("premium") or d.get("plus") else "Unsplash License", page=d["links"]["html"], size=f"{d['width']}x{d['height']}", kind="photo")
def un(p, **k): return ask("https://api.unsplash.com/" + p, {"Authorization": "Client-ID " + key("UNSPLASH_ACCESS_KEY")}, **k)
def unsplash(q, n): return [x for x in ({**un_item(d), "thumb": d["urls"]["small"]} for d in un("search/photos", query=q, per_page=n)["results"]) if "NOT FREE" not in x["rights"]]
def unsplash_get(i): d = un(f"photos/{i}"); un(f"photos/{i}/download"); return d["urls"]["raw"], un_item(d)          # the download call is asked for by Unsplash's API rules
def eu_item(d): one = lambda k: names(d.get(k))[:260]; return dict(id="europeana:" + d["id"].strip("/").replace("/", "~"), title=one("title"), date=one("year"), by=(one("dcCreator") or one("dataProvider"))[:90], rights=(d.get("rights") or ["CHECK"])[0], page=one("edmIsShownAt") or d.get("guid", ""), kind="photo")
EUKEY = os.environ.get("EUROPEANA_API_KEY", "api2demo")          # the key Europeana publishes for trying it out
def europeana(q, n): return [{**eu_item(d), "thumb": (d.get("edmPreview") or [""])[0]} for d in ask("https://api.europeana.eu/record/v2/search.json", wskey=EUKEY, query=q, qf="TYPE:IMAGE", reusability="open", media="true", rows=n)["items"]]
def europeana_get(i): d = ask("https://api.europeana.eu/record/v2/search.json", wskey=EUKEY, query=f'europeana_id:"/{i.replace("~", "/")}"')["items"][0]; return d["edmIsShownBy"][0], eu_item(d)

def index(o=None, workers=5):
    """Two one-line descriptions of each of the 10 million photographs: about 1.6 GB to download, two minutes. The pictures themselves stay on Flickr."""
    from sfx import Remote; import pyarrow as pa, pyarrow.compute as pc, pyarrow.parquet as pq
    F = sorted(x["rfilename"] for x in ask(f"https://huggingface.co/api/datasets/{FLREPO}")["siblings"] if x["rfilename"].endswith(".parquet")); os.makedirs(FLINDEX, exist_ok=True); cols = ["url_source", "caption_florence2_short", "caption_internlm2_short"]
    def one(p):
        out = f"{FLINDEX}/{os.path.basename(p)}"
        if os.path.exists(out): return
        r = Remote(p, repo=FLREPO); f = pq.ParquetFile(r); T = []
        for c in cols:
            m = f.metadata.row_group(0); m = next(m.column(i) for i in range(m.num_columns) if m.column(i).path_in_schema == c); a = m.dictionary_page_offset if m.has_dictionary_page else m.data_page_offset; r.near = (a, a + m.total_compressed_size, r.span(f"bytes={a}-{a + m.total_compressed_size - 1}").content); T.append(f.read(columns=[c]).column(0))
        say = pc.utf8_lower(pc.binary_join_element_wise(*[pc.fill_null(t.cast(pa.string()), "") for t in T[1:]], " | ")); pq.write_table(pa.table({"page": T[0], "say": say}), out + ".part", compression="zstd"); os.replace(out + ".part", out); print(".", end="", flush=True)
    with ThreadPoolExecutor(workers) as ex: list(ex.map(one, F))
    open(FLINDEX + "/ready", "w").write(str(len(F))); print("\nFlickr index ready:", FLINDEX); si_index()
def fl_look(page):
    j = ask("https://www.flickr.com/services/oembed/", url=page, format="json"); i = page.rstrip("/").split("/")[-1]
    return dict(id="flickr:" + i, title=clean(j.get("title"))[:200] or "Untitled", date="", by=clean(j.get("author_name")), rights=(j.get("license") or "NOT FREE") + (f" ({j['license_url']})" if j.get("license_url") else ""), page=page + "/", kind="photo", size=f"{j.get('width')}x{j.get('height')}"), j.get("url"), j.get("thumbnail_url", "").replace("_q.", ".")
def fl_rows(where, args, n):
    import duckdb
    if not os.path.exists(FLINDEX + "/ready"): raise NoIndex()
    return duckdb.connect().execute(f"select page, any_value(say) say, {where}", args).fetchmany(n)
def stems(q): return [w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in "a an the of in on at with and or to for from by".split()]
def flickr(q, n):
    W = stems(q); hit = " + ".join("(say like ?)::int" for _ in W); A = [f"% {w}%" for w in W]
    R = fl_rows(f"max({hit}) hits from read_parquet('{FLINDEX}/*.parquet') where {hit} >= {max(1, len(W) - (len(W) > 2))} group by page order by hits desc, hash(page) limit 400", A + A, 400); seen, P = {}, []
    for p, say, h in R:                                                            # not more than two of one photographer, for variety
        o = p.split("/")[-2]; seen[o] = seen.get(o, 0) + 1
        if seen[o] <= 2: P.append((p, say, h))
    def one(x):
        try: d, _, t = fl_look(x[0]); return {**d, "title": f"{d['title'][:60]} [shows: {x[1].split(' | ')[0][:150]}]", "thumb": t}
        except (requests.HTTPError, Busy): return None                             # taken down since, or not public any more
    with ThreadPoolExecutor(4) as ex: return [d for d in ex.map(one, P[:n]) if d]
def flickr_get(i):
    p = fl_rows(f"0 from read_parquet('{FLINDEX}/*.parquet') where page like ? group by page", ["%/" + i], 1); d, u, _ = fl_look(p[0][0]); d["title"] = f"{d['title'][:80]}: {p[0][1].split(' | ')[0][:150]}"; return u, d
class NoIndex(Exception): pass

SRC = dict(flickr=(flickr, flickr_get), openverse=(openverse, openverse_get), loc=(loc, loc_get), nasa=(nasa, nasa_get), commons=(commons, commons_get), smithsonian=(smithsonian, smithsonian_get), wellcome=(wellcome, wellcome_get), met=(met, met_get),
           pexels=(pexels, pexels_get), pixabay=(pixabay, pixabay_get), unsplash=(unsplash, unsplash_get), europeana=(europeana, europeana_get))
ASKED = ("openverse",)                                                             # only when named
def why(e):
    if isinstance(e, NoKey): return f"needs a free key ({e})"
    if isinstance(e, NoIndex): return "run images.py index first, once per machine"
    t = str(e); return "blocked by this machine's network settings" if any(w in t for w in ("Tunnel", "ProxyError")) else t[:140]

def search(o):
    q = " ".join(o.what); seen = {}; silent = {}; hits = 0; look = []
    def one(s):
        try: return s, SRC[s][0](q, o.max), None
        except Exception as e: return s, [], why(e)
    with ThreadPoolExecutor(6) as ex:
        for s, R, e in ex.map(one, (getattr(o, "in") or ",".join(s for s in SRC if s not in ASKED)).split(",")):
            if e: silent[s] = e; print(f"== {s}: no answer ({e})"); continue
            print(f"== {s}: {len(R)} shown"); seen[s] = len(R)
            for r in R:
                v, w = rights.verdict({**r, "verified": {"basis": r["ground"]} if r.get("ground") else None}); odd = rights.unreal(r); hits += v != "no" and not odd; look += [r] if v != "no" and r.get("thumb") else []
                print(f"{r['id']}  [{v.upper()}]{' NOT A PHOTOGRAPH? (' + odd + ')' if odd else ' ARTWORK' if r.get('kind') == 'art' else ' DOCUMENT' if r.get('kind') == 'scan' else ''} {r.get('size', '')}\n    {r['title'][:170]} | {r['date']} | {r['by'][:60]}\n    {r['rights'][:150]} | {r['page']}")
    if o.sheet and look: tiles([(f"{r['id']} {r.get('size', '')}", thumb(r)) for r in look], o.sheet)
    if o.project and o.shot: e = rights.log(o.project, o.shot, q, list(seen), silent, hits); print(f"\nShot '{o.shot}': {len(e['queries'])} wordings, {len(e['answered'])} libraries answered, {e['hits']} results so far. Look at them: a result is not yet a picture that fits")
def pixels(b):
    from PIL import Image; Image.MAX_IMAGE_PIXELS = None; w, h = Image.open(io.BytesIO(b)).size; return f"{w}x{h}" + (", SMALL: only for something small in the frame" if max(w, h) < 900 else "")
def get(o):
    out = o.out or "assets/raw"; os.makedirs(out, exist_ok=True); p = f"{out}/credits.json"; C = rights._read(p)
    for w in o.what:
        s, i = w.split(":", 1)
        try:
            u, d = SRC[s][1](i); v, y = rights.verdict(d)
            if v == "no": print(f"SKIPPED {w}: {y}"); continue
            r = S.get(u, timeout=180); r.raise_for_status(); ext = os.path.splitext(u.split("?")[0])[1].lower(); ext = ext if ext in (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp") else {"image/png": ".png", "image/tiff": ".tif", "image/webp": ".webp"}.get(r.headers.get("content-type", "").split(";")[0], ".jpg"); f = re.sub(r"[^\w.-]+", "_", w) + ext
            if "image" not in r.headers.get("content-type", "") and not r.content[:4] in (b"\xff\xd8\xff\xe0", b"\xff\xd8\xff\xe1", b"\x89PNG", b"II*\0", b"MM\0*", b"RIFF"): raise IOError(f"{u} is a web page, not a picture")
            open(f"{out}/{f}", "wb").write(r.content); C[f] = {**d, "file": u.split("?")[0]}; print(f"{out}/{f} {len(r.content) / 1e6:.1f} MB {pixels(r.content)} | {check(C[f])}")
        except Exception as e: print("FAILED", w, why(e))
        rights._write(p, C)
def check(c):
    """Verify one licence at its source. Writes c['verified'] if it holds."""
    s = c["id"].split(":", 1)[0]
    try:
        if c.get("verified", {}).get("by") == "hand": return "verified by hand"
        fresh = SRC[s][1](c["id"].split(":", 1)[1])[1] if s != "openverse" else c; v, y = rights.verdict(fresh); basis = fresh.get("ground") or (fresh["rights"] if v in ("free", "credit") else None)
        if s == "openverse": basis = openverse_check(c) if v in ("free", "credit") else None
        c["rights"] = fresh["rights"]
        if v == "no" or not basis: c.pop("verified", None); return f"NOT VERIFIED: {y if v in ('no', 'check') else 'the source page does not show the same licence'}. Read {c['page']}"
        c["verified"] = dict(basis=basis, page=c["page"], date=time.strftime("%Y-%m-%d"), by="source record"); return f"verified, {rights.verdict(c)[0]}: {basis[:90]}" + (f" | mind: {c['mind']}" if c.get("mind") else "")
    except Exception as e: return f"NOT VERIFIED: {why(e)}"
def verify(o):
    root, only = o.what[0], set(o.what[1:]); n = bad = 0
    for p in rights.credit_files(root):
        C = rights._read(p)
        for f, c in C.items():
            if only and f not in only: continue
            if o.basis:
                if not only or not o.page: sys.exit("By hand: name the file, --basis (what the page says and why use is allowed) and --page (where you read it)")
                c["verified"] = dict(basis=o.basis, page=o.page, date=time.strftime("%Y-%m-%d"), by="hand"); r = "verified by hand"
            else: r = check(c)
            n += 1; bad += r.startswith("NOT"); print(f"{f}: {r}")
        rights._write(p, C)
    print(f"{n} pictures, {n - bad} verified" + (f", {bad} may not be used yet" if bad else ""))
def origin(o):
    C = rights.credits(o.what[0]); miss = [f for f in getattr(o, "from") if os.path.basename(f) not in C]
    if miss: sys.exit(f"Not in credits.json: {', '.join(miss)}")
    print(rights.record(o.what[0], o.what[1], kind=o.kind or C[os.path.basename(getattr(o, "from")[0])].get("kind", "photo"), **{"from": [os.path.basename(f) for f in getattr(o, "from")]}), "recorded")
def made(o):
    if not (o.shot and o.why and o.how): sys.exit("Needs --shot (as in the searches), --how (3D render, drawing) and --why (why no real picture fits)")
    e = rights.searches(o.what[0]).get(o.shot, {}); q, s = len(e.get("queries", [])), len(e.get("answered", [])); k = rights.record(o.what[0], o.what[1], kind="made", shot=o.shot, how=o.how, why=o.why, **({"approved": o.approved} if o.approved else {})); print(f"{k} recorded as made ({q} wordings, {s} libraries searched)" + ("" if q >= rights.MIN_QUERIES and s >= rights.MIN_SOURCES else f". NOT ENOUGH: at least {rights.MIN_QUERIES} wordings and {rights.MIN_SOURCES} libraries come first"))
def thumb(r):
    import cv2, numpy as np
    try: return cv2.imdecode(np.frombuffer(S.get(r["thumb"], timeout=20).content, "u1"), 1)
    except Exception: return None
def tiles(L, out):
    """Pictures side by side with their names, so they are chosen by eye and not by title."""
    import cv2, numpy as np
    T = []
    for name, im in L:
        if im is None: print("no picture for", name); continue
        k = min(380 / im.shape[1], 300 / im.shape[0]); q = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = np.full((340, 400, 3), 40, "u1"); c[8:8 + q.shape[0], 10:10 + q.shape[1]] = q; cv2.putText(c, name[:58], (8, 330), 0, .4, (255, 255, 255), 1, 16); T.append(c)
    if not T: return print("No pictures to show")
    T += [np.zeros_like(T[0])] * (-len(T) % 4); cv2.imwrite(out, np.vstack([np.hstack(T[i:i + 4]) for i in range(0, len(T), 4)])); print("look at", out)
def sheet(o):
    import cv2
    L = [(os.path.basename(f), cv2.imread(f)) for f in sorted(glob.glob(o.what[0] + "/*")) if f.lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"))]; tiles([(f"{n[:40]} {i.shape[1]}x{i.shape[0]}" if i is not None else n, i) for n, i in L], o.out or "sheet.jpg")
def credits(o):
    root = o.what[0]; C = rights.credits(root); L = rights.ledger(root); used = {f for e in L.values() for f in e.get("from", [])}; C = {f: c for f, c in C.items() if f in used} if used else C; must = [c for c in C.values() if rights.verdict(c)[0] == "credit"]; esc = lambda s: str(s).replace("|", "/")
    t = "# Picture credits\n\n" + ("## Must be in the video description\n\n" + "".join(f"- \"{c['title'][:80]}\" by {c['by']}, {c['rights'].replace(' (credit required)', '')}, {c['page']}, cut out and coloured\n" for c in must) + "\n" if must else "No licence here requires a credit.\n\n")
    t += "## All pictures\n\n| File | Picture | By | Date | Licence | Verified |\n|---|---|---|---|---|---|\n" + "".join(f"| `{f}` | [{esc(c['title'][:90])}]({c['page']}) | {esc(c['by'])} | {esc(c['date'])} | {esc(c['rights'][:90])} | {esc(c.get('verified', {}).get('basis', 'NO')[:110])}, {c.get('verified', {}).get('date', '')} |\n" for f, c in C.items())
    M = {k: e for k, e in L.items() if e.get("kind") == "made"}; t += "\n## Not real pictures\n\n" + ("".join(f"- `{k}`: {e.get('how')}. {e.get('why')}\n" for k, e in M.items()) if M else "None.\n"); out = o.out or f"{root}/CREDITS.md"; open(out, "w").write(t); print(f"{out}: {len(C)} pictures, {len(must)} need a credit, {len(M)} made")
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("do", choices=["index", "search", "get", "verify", "origin", "made", "sheet", "credits"]); p.add_argument("what", nargs="*")
    for n in ("--in", "--out", "--project", "--shot", "--sheet", "--basis", "--page", "--how", "--why"): p.add_argument(n)
    p.add_argument("--approved", help="the user's own words, if they allowed this made picture"); p.add_argument("--from", nargs="+", default=[]); p.add_argument("--kind", choices=rights.KINDS[:-1]); p.add_argument("--max", type=int, default=8); o = p.parse_args(); globals()[o.do](o)
