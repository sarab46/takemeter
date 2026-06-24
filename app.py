import requests, csv

headers = {"User-Agent": "Mozilla/5.0"}
posts = []

feeds = [
    "https://www.reddit.com/r/worldcup/hot.json?limit=100",
    "https://www.reddit.com/r/worldcup/top.json?limit=100&t=month",
    "https://www.reddit.com/r/worldcup/new.json?limit=100",
]

for url in feeds:
    r = requests.get(url, headers=headers).json()
    for p in r["data"]["children"]:
        d = p["data"]
        text = d.get("selftext") or d.get("title")
        if text and len(text.strip()) > 10:
            posts.append({"text": text.strip(), "label": "", "notes": ""})

# deduplicate
seen = set()
unique = []
for p in posts:
    if p["text"] not in seen:
        seen.add(p["text"])
        unique.append(p)

with open("worldcup_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "label", "notes"])
    writer.writeheader()
    writer.writerows(unique[:220])

print(f"Collected {len(unique[:220])} posts")