import pandas as pd
import requests
import os
import base64
from urllib.parse import quote
from time import sleep
from tqdm import tqdm
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

def get_spotify_token(client_id, client_secret):
    auth_str = f"{client_id}:{client_secret}"
    b64_auth = base64.b64encode(auth_str.encode()).decode()
    headers = {"Authorization": f"Basic {b64_auth}"}
    data = {"grant_type": "client_credentials"}
    try:
        resp = requests.post("https://accounts.spotify.com/api/token", headers=headers, data=data, timeout=10)
        resp.raise_for_status()
        return resp.json()["access_token"]
    except Exception as e:
        print(f"[ERRO AO OBTER TOKEN] {e}")
        return None

def search_album_image(album, token):
    url = f"https://api.spotify.com/v1/search?q={quote(album)}&type=album&limit=1"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("albums", {}).get("items", [])
        return items[0]["images"][0]["url"] if items and items[0]["images"] else ""
    except:
        return ""

def search_artist_image(artist, token):
    url = f"https://api.spotify.com/v1/search?q={quote(artist)}&type=artist&limit=1"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("artists", {}).get("items", [])
        return items[0]["images"][0]["url"] if items and items[0]["images"] else ""
    except:
        return ""

def search_track_image(track, token):
    url = f"https://api.spotify.com/v1/search?q={quote(track)}&type=track&limit=1"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("tracks", {}).get("items", [])
        if items and items[0]["album"]["images"]:
            return (
                items[0]["album"]["images"][0]["url"],
                items[0]["album"]["name"]
            )
        elif items:
            return ("", items[0]["album"]["name"])
        else:
            return ("", "")
    except:
        return ("", "")

def process_albums(token):
    df = pd.read_excel("data/kworb_albums.xlsx")
    df["Álbum imagem"] = ""
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Álbuns"):
        df.at[i, "Álbum imagem"] = search_album_image(row["Álbum"], token)
        sleep(0.2)
    df.to_excel("data/spotify_albums.xlsx", index=False)

def process_artists(token):
    df = pd.read_excel("data/kworb_artistas.xlsx")
    df["Artista imagem"] = ""
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Artistas"):
        df.at[i, "Artista imagem"] = search_artist_image(row["Artista"], token)
        sleep(0.2)
    df.to_excel("data/spotify_artistas.xlsx", index=False)

def process_tracks(token):
    df = pd.read_excel("data/kworb_tracks.xlsx")
    df["Imagem da Música"] = ""
    df["Álbum"] = ""
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Músicas"):
        img, album = search_track_image(row["Música"], token)
        df.at[i, "Imagem da Música"] = img
        df.at[i, "Álbum"] = album
        sleep(0.2)
    df.to_excel("data/spotify_tracks.xlsx", index=False)

def process_tracks_history(token):
    df = pd.read_excel("data/kworb_tracks_history.xlsx")
    df["Imagem da Música"] = ""
    df["Álbum"] = ""
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Histórico"):
        img, album = search_track_image(row["Música"], token)
        df.at[i, "Imagem da Música"] = img
        df.at[i, "Álbum"] = album
        sleep(0.2)
    df.to_excel("data/spotify_tracks_history.xlsx", index=False)

def main():
    token = get_spotify_token(CLIENT_ID, CLIENT_SECRET)
    if not token:
        print("Token inválido. Encerrando.")
        return

    os.makedirs("data", exist_ok=True)
    process_albums(token)
    process_artists(token)
    process_tracks(token)
    process_tracks_history(token)

if __name__ == "__main__":
    main()