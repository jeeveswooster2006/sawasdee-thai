"""Christmas phrase Shorts (fr/es/it) from the paused Christmas story material, Dec 2026."""
import json
LANG = {"fr": "French", "es": "Spanish", "it": "Italian"}
COUNTRY = {"fr": "France", "es": "Spain", "it": "Italy"}
EMO = ["🎄", "🌲", "⭐", "🎁", "🎅"]
def specs():
    d = json.load(open("/home/user/sawasdee-thai/tools/content/christmas-stories.json"))
    out = {}
    for s in d["stories"]:
        L = s["course"]
        items = [dict(path=f"courses/{L}/audio/{L}-story-christmas-{i+1}.mp3", native=p["read"], roman=p.get("roman", ""), en=p["en"],
                      emoji=EMO[i], literal="", kind="phrase") for i, p in enumerate(s["pages"])]
        out[f"{L}-christmas"] = dict(lang=L, kind="phrases", hook=f"Christmas in {COUNTRY[L]}? 5 phrases to say together",
                                     sub="Say each one with your child 🎄", emoji="🎄", pill=f"Christmas in {LANG[L]}", img=f"{L}-christmas.webp", items=items)
    return out
if __name__ == "__main__":
    for k, v in specs().items(): print(k, [(x["native"], x["roman"], x["en"]) for x in v["items"]])
