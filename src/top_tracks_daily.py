import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://kworb.net/spotify/country/global_daily.html"
OUTPUT_PATH = "data/kworb_tracks.xlsx"

response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

table = soup.find_all("table")[0]
rows = table.find_all("tr")[1:]

data = []
for row in rows:
    cols = row.find_all("td")
    if len(cols) < 10:
        continue

    artist_title = cols[2].get_text(strip=True)
    daily_streams = cols[6].get_text(strip=True).replace(",", "")
    total_raw = cols[10].get_text(strip=True)

    # Limpa 'Total', removendo vírgulas e qualquer sufixo (como "(x19)")
    total_clean = total_raw.split()[0].replace(",", "")

    try:
        data.append({
            "Artista e Música": artist_title,
            "Streams Diários": int(daily_streams),
            "Total de Streams": int(total_clean)
        })
    except ValueError:
        print(f"[ERRO] Linha ignorada com total inválido: {total_raw}")

df = pd.DataFrame(data)

# Cria DataFrame
df = pd.DataFrame(data)

# Separa 'Artista e Música' corretamente (sem espaços ao redor do hífen)
df[['Artista', 'Música']] = df['Artista e Música'].str.split('-', n=1, expand=True)
df['Artista'] = df['Artista'].str.strip()
df['Música'] = df['Música'].str.strip()

# Remove a coluna antiga
df.drop(columns=['Artista e Música'], inplace=True)

# Reorganiza colunas
df = df[['Artista', 'Música', 'Streams Diários', 'Total de Streams']]

# Salva Excel
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
if os.path.exists(OUTPUT_PATH):
    os.remove(OUTPUT_PATH)

df.to_excel(OUTPUT_PATH, index=False)
print(f"Arquivo final gerado com {len(df)} músicas: {OUTPUT_PATH}")