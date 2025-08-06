# top_2500_tracks_history.py

import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://kworb.net/spotify/country/global_daily_totals.html"
OUTPUT_PATH = "data/kworb_tracks_history.xlsx"

response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

table = soup.find_all("table")[0]
rows = table.find_all("tr")[1:]

data = []
for row in rows:
    artist_td = row.find("td", class_="text mp")
    cols = row.find_all("td")

    if artist_td is None or len(cols) < 7:
        continue

    links = artist_td.find_all("a")
    if len(links) < 2:
        continue

    artista = links[0].get_text(strip=True)
    musica = links[1].get_text(strip=True)
    total_raw = cols[6].get_text(strip=True)
    total_clean = total_raw.split()[0].replace(",", "")

    try:
        data.append({
            "Artista": artista,
            "Música": musica,
            "Total de Streams": int(total_clean)
        })
    except ValueError:
        print(f"[ERRO] Linha ignorada com total inválido: {total_raw}")

df = pd.DataFrame(data).head(1000)

df["IDTrack"] = [f"{str(i+1).zfill(4)}" for i in range(len(df))]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
if os.path.exists(OUTPUT_PATH):
    os.remove(OUTPUT_PATH)

df.to_excel(OUTPUT_PATH, index=False)
print(f"Arquivo gerado com {len(df)} músicas: {OUTPUT_PATH}")