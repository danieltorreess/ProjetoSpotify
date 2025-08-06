# top_albums.py

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://kworb.net/spotify/albums.html"
OUTPUT_PATH = "data/kworb_albums.xlsx"

response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

table = soup.find("table")
rows = table.find_all("tr")[1:]

data = []

for row in rows:
    tds = row.find_all("td")
    if len(tds) < 3:
        continue

    first_td = tds[0]
    div = first_td.find("div")
    if not div or not div.find("a"):
        continue

    artista_raw = div.get_text(separator="|", strip=True)
    parts = artista_raw.split("|")

    if len(parts) < 2:
        continue

    artista = parts[0].strip(" -")
    album = parts[1].strip()
    streams = tds[1].text.strip().replace(",", "")
    daily = tds[2].text.strip().replace(",", "")

    data.append({
        "Artista": artista,
        "Álbum": album,
        "Streams Totais": int(streams),
        "Streams Diários": int(daily)
    })

df = pd.DataFrame(data)

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
if os.path.exists(OUTPUT_PATH):
    os.remove(OUTPUT_PATH)

df.to_excel(OUTPUT_PATH, index=False)
print(f"Arquivo gerado com {len(df)} álbuns: {OUTPUT_PATH}")