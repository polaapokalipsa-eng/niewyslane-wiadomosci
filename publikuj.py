#!/usr/bin/env python3
"""Publikuje kolejny zaplanowany wpis na @niewyslanewiadomosci (Instagram Graph API)."""
import json, os, sys, time, urllib.parse, urllib.request, datetime, zoneinfo

TOKEN = os.environ["IG_ACCESS_TOKEN"]
IG = os.environ["IG_USER_ID"]
REPO = os.environ.get("GITHUB_REPOSITORY", "polaapokalipsa-eng/niewyslane-wiadomosci")
BRANCH = os.environ.get("BRANCH", "main")
API = "https://graph.facebook.com/v21.0"
DRY = os.environ.get("DRY_RUN") == "1"
FORCE_DAY = os.environ.get("FORCE_DAY", "").strip()

def url(path):
    return f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/" + urllib.parse.quote(path)

def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(f"{API}/{path}?{data.decode()}")
    else:
        req = urllib.request.Request(f"{API}/{path}", data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        body = body.replace(TOKEN, "***")
        raise SystemExit(f"API błąd {e.code}: {body}")

def wait(cid, tries=60):
    for _ in range(tries):
        s = call("GET", cid, fields="status_code,status")
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Kontener {cid}: {s}")
        time.sleep(5)
    raise SystemExit(f"Kontener {cid}: timeout")

def publish(cid):
    wait(cid)
    return call("POST", f"{IG}/media_publish", creation_id=cid)["id"]

def post(item):
    cap, f = item["caption"], item["files"]
    if item["kind"] == "post":
        c = call("POST", f"{IG}/media", image_url=url(f[0]), caption=cap)["id"]
    elif item["kind"] == "carousel":
        kids = [call("POST", f"{IG}/media", image_url=url(p), is_carousel_item="true")["id"] for p in f]
        for k in kids: wait(k)
        c = call("POST", f"{IG}/media", media_type="CAROUSEL", children=",".join(kids), caption=cap)["id"]
    else:
        c = call("POST", f"{IG}/media", media_type="REELS", video_url=url(f[0]), caption=cap,
                 share_to_feed="true", **({"cover_url": url(item["cover"])} if item.get("cover") else {}))["id"]
    return publish(c)

def story(item):
    try:
        c = call("POST", f"{IG}/media", media_type="STORIES", image_url=url(item["story"]))["id"]
        return publish(c)
    except BaseException as e:
        print("Story nieudane (pomijam):", e)

def main():
    posts = json.load(open("posts.json", encoding="utf-8"))
    done = json.load(open("published.json")) if os.path.exists("published.json") else {}
    today = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Warsaw")).date().isoformat()
    if FORCE_DAY:
        todo = [p for p in posts if str(p["day"]) == FORCE_DAY]
    else:
        todo = [p for p in posts if str(p["day"]) not in done and p["date"] <= today]
    if not todo:
        print("Nic do publikacji dziś.", today); return
    item = todo[0]
    print(f"Dzień {item['day']} ({item['kind']}) data {item['date']}")
    if DRY:
        print("DRY RUN:", item["files"], url(item["files"][0])); return
    if os.environ.get("TEST_ONLY") == "1":
        f = item["files"][0]
        if item["kind"] == "reel":
            c = call("POST", f"{IG}/media", media_type="REELS", video_url=url(f), caption="test", share_to_feed="true")["id"]
        else:
            c = call("POST", f"{IG}/media", image_url=url(f), caption="test")["id"]
        for _ in range(20):
            s = call("GET", c, fields="status_code,status"); print(s)
            if s.get("status_code") in ("FINISHED", "ERROR", "EXPIRED"): break
            time.sleep(6)
        return
    mid = post(item)
    done[str(item["day"])] = {"media_id": mid, "at": datetime.datetime.utcnow().isoformat() + "Z"}
    json.dump(done, open("published.json", "w"), indent=1)
    print("Opublikowano:", mid)
    sid = story(item)
    if sid:
        done[str(item["day"])]["story_id"] = sid
        json.dump(done, open("published.json", "w"), indent=1)

if __name__ == "__main__":
    main()
