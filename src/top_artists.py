import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://kworb.net/spotify/listeners.html"
OUTPUT_PATH = "data/kworb_artistas.xlsx"

# Faz scraping da página
response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

table = soup.find_all("table")[0]
rows = table.find_all("tr")[1:]

data = []
for row in rows:
    cols = row.find_all("td")
    if len(cols) < 6:
        continue

    artist = cols[1].get_text(strip=True)
    # Remove vírgulas antes de converter para int
    listeners_text = cols[2].get_text(strip=True).replace(",", "")
    monthly_listeners = int(listeners_text)

    data.append({
        "artist": artist,
        "monthly_listeners": monthly_listeners
    })

# Cria DataFrame e renomeia colunas
df = pd.DataFrame(data, columns=["artist", "monthly_listeners"])
df.rename(columns={
    "artist": "Artista",
    "monthly_listeners": "Ouvintes mensais"
}, inplace=True)

# Filtra as 1000 primeiras linhas
df = df.head(1000)

# Garante que pasta existe
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# Remove arquivo antigo se existir
if os.path.exists(OUTPUT_PATH):
    os.remove(OUTPUT_PATH)

# Salva o novo arquivo limpo
df.to_excel(OUTPUT_PATH, index=False)

print(f"Arquivo Excel salvo com {len(df)} artistas: {OUTPUT_PATH}")