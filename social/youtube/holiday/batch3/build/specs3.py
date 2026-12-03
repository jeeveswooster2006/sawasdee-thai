"""Batch 3 grown-up Shorts (3 Dec 2026): getting around + at the airport, from recorded Travel-unit words."""
import os
from specs import index, audio, COUNTRY, LANG, FLAG
TOP = {
 "transport": ("Family trip to {c}?", "4 {l} words for getting around", "🚆", {"th": ["trv-l1-3","trv-l1-1","trv-l1-4","trv-l2-0"], "x": ["trv-l1-1","trv-l1-2","trv-l1-3","trv-l2-3"]}),
 "airport": ("Flying to {c}?", "4 {l} words for the airport", "✈️", {"th": ["pl-l1-5","trv-l2-1","trv-l2-2","trv-l2-4"], "x": ["trv-l2-0","trv-l2-1","trv-l2-2","trv-l2-5"]}),
}
C="/home/user/sawasdee-thai/"
def specs():
    ix=index(); out={}
    for L in ("th","fr","es","it"):
        for t,(h,s,e,ids) in TOP.items():
            items=[]
            for i in (ids["th"] if L=="th" else [f"{L}-{x}" for x in ids["x"]]):
                w=ix[i]; p=audio(L,i); assert os.path.exists(C+p), p
                items.append(dict(path=p,id=i,native=w.get("thai") if L=="th" else w.get("text") or w.get("thai"),roman=w.get("roman","") if L=="th" else "",en=w["en"],emoji=w.get("emoji",""),literal="",kind="phrase"))
            out[f"{L}-{t}"]=dict(lang=L,kind="phrases",hook=h.format(c=COUNTRY[L],l=LANG[L]),sub=s.format(c=COUNTRY[L],l=LANG[L]),emoji=e,items=items)
    return out
if __name__=="__main__":
    for k,v in specs().items(): print(k,"|",v["hook"],"|",v["sub"],"|",[(x["native"],x["roman"],x["en"],x["emoji"]) for x in v["items"]])
