#!/usr/bin/env python3
"""Zbiera statystyki ostatnich wpisów i zapisuje raport w raporty/."""
import os, json, urllib.parse, urllib.request, datetime
TOKEN=os.environ["IG_ACCESS_TOKEN"]; IG=os.environ["IG_USER_ID"]; API="https://graph.facebook.com/v21.0"
def get(path, **p):
    p["access_token"]=TOKEN
    try:
        with urllib.request.urlopen(f"{API}/{path}?"+urllib.parse.urlencode(p),timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error":e.read().decode().replace(TOKEN,"***")[:300]}
acc=get(IG,fields="username,followers_count,media_count")
media=get(f"{IG}/media",fields="id,caption,media_type,timestamp,like_count,comments_count,permalink",limit=15).get("data",[])
today=datetime.date.today().isoformat()
L=[f"# Raport {today} — @{acc.get('username')}",f"Obserwujący: **{acc.get('followers_count')}**, wpisów: {acc.get('media_count')}\n",
"| Data | Typ | Zasięg | Wyśw. | Polub. | Kom. | Zapisy | Udost. | Opis |","|---|---|---|---|---|---|---|---|---|"]
for m in media:
    metrics="reach,saved,shares,views" 
    ins=get(f"{m['id']}/insights",metric=metrics)
    d={x["name"]:x["values"][0]["value"] for x in ins.get("data",[])} if "data" in ins else {}
    if "error" in ins: d={"err":ins["error"][:80]}
    cap=(m.get("caption") or "").split("\n")[0][:40].replace("|","/")
    L.append(f"| {m['timestamp'][:10]} | {m['media_type']} | {d.get('reach','-')} | {d.get('views','-')} | {m.get('like_count',0)} | {m.get('comments_count',0)} | {d.get('saved','-')} | {d.get('shares','-')} | {cap} |"+(f" {d['err']}" if 'err' in d else ""))
txt="\n".join(L); print(txt)
open(f"raporty/{today}.md","w",encoding="utf-8").write(txt+"\n")
