"""Batch 6: 8 more 'sayings that make no sense in English' Shorts (Fun sayings recordings), Dec 2026."""
from specs import index, audio
G = {
 "th-sayings3": ["fun1-l1-2", "fun2-l1-5", "fun3-l1-2"],
 "th-sayings4": ["fun1-l1-1", "fun2-l1-0", "fun3-l1-5"],
 "fr-sayings3": ["fr-fun1-l1-5", "fr-fun2-l1-0", "fr-fun3-l1-0"],
 "fr-sayings4": ["fr-fun1-l1-1", "fr-fun2-l1-2", "fr-fun3-l1-1"],
 "es-sayings3": ["es-fun1-l1-1", "es-fun2-l1-5", "es-fun3-l1-5"],
 "es-sayings4": ["es-fun1-l1-2", "es-fun1-l1-4", "es-fun3-l1-6"],
 "it-sayings3": ["it-fun2-l1-2", "it-fun2-l1-3", "it-fun3-l1-6"],
 "it-sayings4": ["it-fun1-l1-2", "it-fun2-l1-6", "it-fun3-l1-1"],
}
LANG = {"th": "Thai", "fr": "French", "es": "Spanish", "it": "Italian"}
def specs():
    ix = index(); out = {}
    for k, ids in G.items():
        L = k[:2]; items = []
        for i in ids:
            w = ix[i]
            items.append(dict(path=audio(L, i), id=i, native=w.get("thai") if L == "th" else w["text"], roman=w.get("roman", "") if L == "th" else "",
                              en=w["en"], emoji=w.get("emoji", ""), literal=(w.get("note") or "").replace("Word for word: ", ""), kind="saying"))
        out[k] = dict(lang=L, kind="sayings", hook=f"More {LANG[L]} sayings that make no sense in English", sub="3 real sayings, word for word 😂", emoji="🤯", pill=f"{LANG[L]} sayings", items=items)
    return out
if __name__ == "__main__":
    for k, v in specs().items(): print(k, [(x["native"], x["literal"], x["en"]) for x in v["items"]])
