import sys, json, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import DAYS, TAGS
out=[]
for d in DAYS:
    n=len(d["slides"])
    if d["kind"]=="reel":
        files=[f"reels/dzien-{d['day']:02d}-reel.mp4"]; cover=f"grafiki/dzien-{d['day']:02d}-reel.png"
    else:
        files=[f"grafiki/dzien-{d['day']:02d}-{d['kind']}"+(f"-{i}" if n>1 else "")+".png" for i in range(1,n+1)]; cover=None
    out.append(dict(day=d["day"],date=d["date"],kind=d["kind"],files=files,cover=cover,caption=d["caption"]+"\n\n"+TAGS,story=f"stories/story-dzien-{d['day']:02d}.png"))
json.dump(out, open(sys.argv[1],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
