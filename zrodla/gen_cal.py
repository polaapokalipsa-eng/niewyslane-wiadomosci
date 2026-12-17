import sys; sys.path.insert(0,'.')
from content import DAYS, TAGS
kind={"post":"Post (jedna grafika)","carousel":"Karuzela","reel":"Reel"}
out=["# Kalendarz 30 dni — @niewyslanewiadomosci\n","Start: 17.12.2026. Dzień 1 opublikowany 17.12. Publikacja codziennie o 19:30. Grafiki: `grafiki/`, wideo: `reels/`, Stories: `stories/`.\n","Zasada: żadnych wymyślonych „wiadomości od obserwujących”.\n","| Dzień | Data | Format | Temat |\n|---|---|---|---|"]
for d in DAYS: out.append(f"| {d['day']} | {d['date']} | {kind[d['kind']]} | {d['title']} |")
for d in DAYS:
    n=len(d["slides"])
    out.append(f"\n---\n\n## Dzień {d['day']} ({d['date']}, {d['time']}) — {kind[d['kind']]}: {d['title']}\n")
    if d['kind']=="reel":
        r=d['reel']; out.append(f"**Długość:** {r['length']}  \n**Hook:** {r['hook']}  \n**Tekst na ekranie:**\n"+"\n".join(f"- {x}" for x in r['onscreen'])+f"\n\n**Wideo:** `reels/dzien-{d['day']:02d}-reel.mp4`\n")
    else:
        files=[f"dzien-{d['day']:02d}-{d['kind']}"+(f"-{i}" if n>1 else "")+".png" for i in range(1,n+1)]
        out.append("**Grafiki:** "+", ".join(f"`grafiki/{f}`" for f in files)+"\n")
    out.append(f"**Opis (caption):**\n\n{d['caption']}\n\n{TAGS}\n")
    out.append(f"**Stories (`stories/story-dzien-{d['day']:02d}.png`):** {d['story']}\n")
open("/Users/mindproductions/Documents/INSTAGRAM NIEWYSLANE WIADOMOSCI/kalendarz-30-dni.md","w",encoding="utf-8").write("\n".join(out))
