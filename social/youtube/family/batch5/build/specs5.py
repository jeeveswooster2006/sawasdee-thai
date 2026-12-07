"""Batch 5 parent Shorts (7 Dec 2026): family, food, weather, days and feelings from recorded lesson words.
Each course numbers its words differently, so ids are chosen per language by meaning."""
import os
from specs import index, audio, COUNTRY, LANG, FLAG
EU = ("fr", "es", "it")
TOP = {
 "family": ("Teaching your child {l}?", "Say your family in {l}", "👨‍👩‍👧",
            {"th": ["fam-l1-0", "fam-l1-1", "fam-l1-2", "fam-l1-5", "fam-l2-4"], "eu": ["fam-l1-0", "fam-l1-1", "fam-l1-2", "fam-l1-3", "fam-l2-5"]}),
 "food": ("Learning {l} as a family?", "5 words for the dinner table", "🍽️",
          {"th": ["food-l1-0", "food-l1-1", "food-l1-2", "food-l1-5", "food-l2-5"], "eu": ["food-l1-0", "food-l1-1", "food-l1-3", "food-l2-0", "food-l2-4"]}),
 "weather": ("Teaching your child {l}?", "What's the weather like? 4 words", "🌦️",
             {"th": ["wx-l1-0", "wx-l1-1", "wx-l1-2", "wx-l1-3"], "eu": ["wx-l1-0", "wx-l1-1", "wx-l1-3", "wx-l1-2"]}),
 "days": ("Learning {l} as a family?", "The 7 days of the week", "📅",
          {"th": ["time-l1-0", "time-l1-1", "time-l1-2", "time-l1-3", "time-l1-4", "time-l2-0", "time-l2-1"], "eu": ["time-l1-0", "time-l1-1", "time-l1-2", "time-l1-3", "time-l1-4", "time-l2-0", "time-l2-1"]}),
 "feelings": ("Teaching your child {l}?", "How do you feel? 4 words", "😊",
              {"th": ["feel-l1-0", "feel-l1-1", "feel-l1-4", "feel-l1-2"], "eu": ["feel-l1-0", "feel-l1-1", "feel-l1-2", "feel-l1-3"]}),
}
DAY = ["📅"] * 7
C = "/home/user/sawasdee-thai/"
def specs():
    ix = index(); out = {}
    for L in ("th",) + EU:
        for t, (h, s, e, ids) in TOP.items():
            items = []
            for n, base in enumerate(ids["th" if L == "th" else "eu"]):
                i = base if L == "th" else f"{L}-{base}"
                w = ix[i]; p = audio(L, i); assert os.path.exists(C + p), p
                emo = w.get("emoji") or (DAY[n] if t == "days" else "")
                items.append(dict(path=p, id=i, native=w.get("thai") if L == "th" else w.get("text") or w.get("thai"),
                                  roman=w.get("roman", "") if L == "th" else "", en=w["en"], emoji=emo, literal="", kind="phrase"))
            out[f"{L}-{t}"] = dict(lang=L, kind="phrases", hook=h.format(l=LANG[L]), sub=s.format(l=LANG[L]), emoji=e, items=items, pill="Family " + LANG[L])
    return out
if __name__ == "__main__":
    for k, v in specs().items(): print(k, "|", v["sub"], "|", [(x["native"], x["roman"], x["en"], x["emoji"]) for x in v["items"]])
