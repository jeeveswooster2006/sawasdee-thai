"""Batch 4 parent Shorts (7 Dec 2026): colours and counting to five, from recorded lesson words."""
import os
from specs import index, audio, COUNTRY, LANG, FLAG
EMO = {"col-l1-0": "🔴", "col-l1-1": "🔵", "col-l1-2": "🟢", "col-l1-3": "🟡"}
TOP = {
 "colours": ("Teaching your child {l}?", "4 colours to say together", "🎨", ["col-l1-0", "col-l1-1", "col-l1-2", "col-l1-3"]),
 "count": ("Learning {l} as a family?", "Count to 5 together", "🖐️", ["n1-l1-0", "n1-l1-1", "n1-l1-2", "n1-l1-3", "n1-l1-4"]),
}
C = "/home/user/sawasdee-thai/"
def specs():
    ix = index(); out = {}
    for L in ("th", "fr", "es", "it"):
        for t, (h, s, e, ids) in TOP.items():
            items = []
            for base in ids:
                i = base if L == "th" else f"{L}-{base}"
                w = ix[i]; p = audio(L, i); assert os.path.exists(C + p), p
                items.append(dict(path=p, id=i, native=w.get("thai") if L == "th" else w.get("text") or w.get("thai"),
                                  roman=w.get("roman", "") if L == "th" else "", en=w["en"], emoji=w.get("emoji") or EMO.get(base, ""),
                                  literal="", kind="phrase"))
            out[f"{L}-{t}"] = dict(lang=L, kind="phrases", hook=h.format(c=COUNTRY[L], l=LANG[L]), sub=s, emoji=e, items=items)
    # One extra for the Thai for kids guide (nongchang.co.uk/thai-for-kids).
    items = []
    for i in ["b1-l1-0", "b1-l1-1", "fam-l1-0", "fam-l1-1", "food-l2-5"]:
        w = ix[i]; p = audio("th", i); assert os.path.exists(C + p), p
        items.append(dict(path=p, id=i, native=w["thai"], roman=w.get("roman", ""), en=w["en"], emoji=w.get("emoji", ""), literal="", kind="phrase"))
    out["th-kids"] = dict(lang="th", kind="phrases", hook="Teaching your kids Thai?", sub="5 first words to learn together", emoji="🐘", items=items)
    return out
if __name__ == "__main__":
    for k, v in specs().items(): print(k, "|", v["hook"], "|", v["sub"], "|", [(x["native"], x["roman"], x["en"], x["emoji"]) for x in v["items"]])
