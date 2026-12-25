"""Write down for every working picture which download it was made from (assets/pictures.json, read by audit.py)."""
import json, os, re, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); src = open(P + "/tools/prep.py").read()
C = json.load(open(P + "/assets/raw/credits.json")); q = P + "/assets/pictures.json"; L = json.load(open(q)) if os.path.exists(q) else {}
for n, f in re.findall(r'"(\w+)": \("([\w.@-]+)"', src): L[f"set/{n}.jpg"] = {"kind": C[f].get("kind", "photo"), "from": [f]}
for n, f in (("doc_act", "doc_act33.png"), ("doc_frb", "doc_frb33.png"), ("doc_memo", "doc_memo70.png")): L[f"set/{n}.jpg"] = {"kind": "scan", "from": [f]}
def like(new, old): L[f"cut/{new}.webp"] = dict(L[f"cut/{old}.webp"])
raw = dict(toA0="flickr_4022861993.jpg", toB0="flickr_27595212043.jpg", car0="flickr_51791252910.jpg", eldo0="flickr_42690607671.jpg", patman0="loc_2020631033.tif", case0="flickr_18808652991.jpg", toast0="flickr_42012916852.jpg", bow0="flickr_51243869206.jpg", umb="flickr_51476953406.jpg", bankB="loc_2015630059.jpg", bankA="loc_2018700866.tif", bankD="loc_ct0400_1.tif", bill="flickr_38832491274.jpg",
           coin="flickr_60952153.jpg", dogF="flickr_30929019640.jpg", vaultdoor="loc_ca1295_18.tif", plug="flickr_4106215673.jpg", capitol="loc_2011630697.jpg", seniorW="loc_2026162962.tif", tvset="loc_2026160324.tif", crowdL="loc_2002709319.tif", crowdM="loc_2002709319.tif", crowdR="loc_2002709319.tif", proxmire="loc_2024639947.tif", volcker="loc_2024630612.tif")
for n, f in raw.items(): assert f in C, f; L[f"cut/{n}.webp"] = {"kind": "photo", "from": [f]}
for n in ("toA", "toA_mid", "toA_front"): like(n, "toA0")
like("bankB2", "bankB"); like("toastS", "toast0"); like("billS", "bill"); like("plug3", "plug")
json.dump(L, open(q, "w"), indent=1, ensure_ascii=False); print(len(L), "origins; files without one:", [f"{d}/{f}" for d in ("set", "cut") for f in sorted(os.listdir(f"{P}/assets/{d}")) if not f.endswith("_check.jpg") and f"{d}/{f}" not in L])
