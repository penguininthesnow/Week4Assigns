import urllib.request
import json
import csv

# === Step 1. 下載 HTML ===
url_ch = "https://resources-wehelp-taiwan-b986132eca78c0b5eeb736fc03240c2ff8b7116.gitlab.io/hotels-ch"
url_en = "https://resources-wehelp-taiwan-b986132eca78c0b5eeb736fc03240c2ff8b7116.gitlab.io/hotels-en"

def fetch_json(url):
    with urllib.request.urlopen(url) as response:
        data = json.load(response)
    return data["list"]

# 抓取json
hotels_ch = fetch_json(url_ch)
hotels_en = fetch_json(url_en)


# === Step 3. 合併中英文資料 ===
en_map = {h["_id"]: h for h in hotels_en}
merged = []

for h in hotels_ch:
    en = en_map.get(h["_id"], {})
    merged.append({
        "id": h["_id"],
        "name_ch": h["旅宿名稱"],
        "name_en": en.get("hotel name", ""),
        "phone":h["電話或手機號碼"],
    })


# === Step 4. 輸出 hotels.json ===
import json

with open("hotels.json", "w", encoding="utf-8", newline="") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)
    # writer = json.writer(f)
    # for h in merged:
    #     writer.writerow([
    #         h["id"],  h["name_ch"], h["name_en"], h["phone"]
    #     ])



