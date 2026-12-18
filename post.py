import os, sys, json, time, urllib.parse, requests
GRAPH = "https://graph.facebook.com/v21.0"
REPO = os.environ.get("GITHUB_REPOSITORY", "thesmartybum/poster")
IG = os.environ["IG_USER_ID"]; TOKEN = os.environ["IG_TOKEN"]
CAPTIONS = {
 "01-roommate.mp4": "Send this to the friend who keeps eating your food \U0001F602 #smartybum #3danimation #funny #relatable #comedy",
 "02-dog.mp4": "Tag the neighbour whose dog does this \U0001F602 #smartybum #3danimation #funny #relatable #comedy",
 "03-bear.mp4": "Send this to your gym buddy \U0001F602 #smartybum #3danimation #funny #gym #comedy",
 "04-seagull.mp4": "Never trust a seagull with your chips \U0001F602 #smartybum #3danimation #funny #comedy",
 "05-landlord.mp4": "Tag your landlord (or don't) \U0001F602 #smartybum #3danimation #funny #relatable #comedy",
 "06-pigeon-boss.mp4": "When your boss is a literal pigeon \U0001F602 #smartybum #3danimation #funny #relatable #comedy",
 "07-ex-goat.mp4": "Send this to your ex (or don't) \U0001F602 #smartybum #3danimation #funny #comedy",
 "08-mum-carrot.mp4": "Eat your vegetables \U0001F602 #smartybum #3danimation #funny #comedy",
 "09-karen-eagle.mp4": "Karen asked for the manager \U0001F602 #smartybum #3danimation #funny #relatable #comedy",
 "10-moose.mp4": "Never argue with a parking inspector \U0001F602 #smartybum #3danimation #funny #comedy",
}
VDIR = "videos" if os.path.isdir("videos") else "."
PREFIX = (VDIR + "/") if VDIR != "." else ""
state = json.load(open("posted.json")) if os.path.exists("posted.json") else []
todo = [f for f in sorted(os.listdir(VDIR)) if f.endswith(".mp4") and f not in state]
if not todo:
    print("No new videos in the queue."); sys.exit(0)
name = todo[0]
url = f"https://raw.githubusercontent.com/{REPO}/main/{PREFIX}{urllib.parse.quote(name)}"
cap = CAPTIONS.get(name, "Smarty Bum strikes again \U0001F602 #smartybum #3danimation #funny #comedy")
print("Posting", name, url)
r = requests.post(f"{GRAPH}/{IG}/media", data={"media_type": "REELS", "video_url": url, "caption": cap, "share_to_feed": "true", "access_token": TOKEN}); print(r.text); r.raise_for_status()
cid = r.json()["id"]
for _ in range(60):
    s = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code,status", "access_token": TOKEN}).json(); print(s)
    if s.get("status_code") == "FINISHED": break
    if s.get("status_code") == "ERROR": sys.exit("Instagram could not process the video")
    time.sleep(10)
else:
    sys.exit("Timed out waiting for Instagram")
r = requests.post(f"{GRAPH}/{IG}/media_publish", data={"creation_id": cid, "access_token": TOKEN}); print(r.text); r.raise_for_status()
state.append(name); json.dump(state, open("posted.json", "w"))
print("Posted", name)
