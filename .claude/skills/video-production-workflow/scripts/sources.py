"""Find and read original sources: books, memoirs, manuals, magazines and reports scanned by the Internet Archive. Free, no account.

  python sources.py find "typewriter history" [--max 8] [--before 1930]     items whose title or description fits
  python sources.py inside '"type bars" Sholes telegraph' [--max 6]          search the words INSIDE millions of scanned books (slow, up to a minute)
  python sources.py read storyoftypewrite00unse --about "sholes|keyboard" [--context 350] [--max 8]    the passages of one item around these words

Scanned text has reading errors: check names, numbers and quotes against a second passage. Quote with the item's page as the link: https://archive.org/details/<id>"""
import argparse, html, json, re, sys, time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
A = "https://archive.org/"
def ask(u, t=60, **k):
    """Plain Python on purpose: research starts before anything is installed."""
    for i in range(3):
        try: return urlopen(Request(u + ("?" + urlencode(k, doseq=True) if k else ""), headers={"User-Agent": "video-research-tool/1.0"}), timeout=t).read().decode("utf-8", "replace")
        except HTTPError as e:
            if e.code < 429: sys.exit(f"archive.org answered {e.code} for {u}")
        except (URLError, TimeoutError, ConnectionError): pass
        time.sleep(3 * (i + 1))
    sys.exit("archive.org does not answer right now, or this session's network blocks it")
one = lambda v: v[0] if isinstance(v, list) and v else v or ""
clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", str(s)))).strip()
def show(i, title, year, by, extra=""): print(f"{i}\n    {clean(one(title))[:130]} | {str(one(year))[:10]} | {clean(one(by))[:60]} | {A}details/{i}" + (f"\n    ...{extra}..." if extra else ""))
def find(o):
    w = " AND ".join(re.findall(r'"[^"]+"|\S+', o.what)); q = f"(title:({w}) OR subject:({w}) OR description:({w})) AND mediatype:texts" + (f" AND year:[1000 TO {o.before}]" if o.before else ""); D = json.loads(ask(A + "advancedsearch.php", **{"q": q, "fl[]": ["identifier", "title", "year", "creator"], "rows": o.max, "sort[]": "downloads desc", "output": "json"}))["response"]["docs"]
    [show(d["identifier"], d.get("title"), d.get("year"), d.get("creator")) for d in D]; D or print("Nothing found. Try fewer or older words.")
def inside(o):
    print("(searching inside books, this can take a minute)", file=sys.stderr)
    H = json.loads(ask(A + "services/search/beta/page_production/", 90, service_backend="fts", user_query=o.what, hits_per_page=o.max)).get("response", {}).get("body", {}).get("hits", {}).get("hits", [])
    for h in H: f = h["fields"]; show(one(f.get("identifier")), f.get("title"), f.get("year") or f.get("date"), f.get("creator"), clean(" ... ".join((h.get("highlight") or {}).get("text", [])[:2])).replace("{{{", "").replace("}}}", "")[:600])
    H or print("Nothing found. All words must appear together, so try two or three.")
def read(o):
    F = [f["name"] for f in json.loads(ask(A + f"metadata/{o.what}/files")).get("result", []) if f["name"].endswith("_djvu.txt")]; F or sys.exit("This item has no readable text, so nothing was searched.")
    k = empty = 0
    for n in F[:o.files]:
        t = ask(A + f"stream/{o.what}/{quote(n)}"); t = t[t.find("<pre>") + 5:t.rfind("</pre>")] if "<pre>" in t else ""; t = re.sub(r"(?<=[a-z])- (?=[a-z])", "", clean(t)); w = len(t.split())
        if w < 20: empty += 1; continue
        if not o.about: print(f"== {n}: {w} words\n{t[:o.context * 6]}"); continue
        end, first = -1, True
        for m in re.finditer(o.about, t, re.I):
            if m.start() < end: continue
            if k >= o.max: print("More matches exist. Narrow the words or raise --max."); return
            if first: print(f"== {n}: {w} words"); first = False
            a, end = max(0, m.start() - o.context), m.end() + o.context; k += 1; print(f"[{100 * m.start() // len(t)}% in] ...{t[a:end]}...\n")
    done = min(len(F), o.files) - empty
    if o.about and not k: print(f"No match in the {done} text file(s) that could be read.")
    if empty: print(f"{empty} file(s) gave no text (often books that can only be borrowed). They were NOT searched, so this is no sign that the words are missing.")
    if len(F) > o.files: print(f"{len(F) - o.files} more text files in this item were NOT searched. Raise --files.")
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("do", choices=["find", "inside", "read"]); p.add_argument("what"); p.add_argument("--max", type=int, default=8); p.add_argument("--before", type=int); p.add_argument("--about"); p.add_argument("--context", type=int, default=350); p.add_argument("--files", type=int, default=12); o = p.parse_args(); globals()[o.do](o)
