# 🎧 Projeto Spotify Insights

Este projeto realiza **web scraping** e integração com a **API do Spotify** para obter dados atualizados de artistas, músicas e álbuns mais populares. O objetivo final é consolidar essas informações em arquivos Excel, usados posteriormente em visualizações no Power BI.

# 📂 Estrutura do Projeto
PROJETOSPOTIFY/
│
├── .env.example            
├── .gitignore               
├── requirements.txt       
├── README.md               
│
├── data/                    
│   ├── kworb_albums.xlsx
│   ├── kworb_artistas.xlsx
│   ├── kworb_tracks.xlsx
│   ├── kworb_tracks_history.xlsx
│   ├── spotify_albums.xlsx
│   ├── spotify_artistas.xlsx
│   ├── spotify_tracks.xlsx
│   └── spotify_tracks_history.xlsx
│
├── Design/                 
│   ├── Home.png
│   ├── Albuns.png
│   ├── Artistas.png
│   ├── Charts.png
│   └── Menu.png
│
├── src/                     
│   ├── spotify_api.py
│   ├── top_albums.py
│   ├── top_artists.py
│   ├── top_tracks_daily.py
│   ├── top_tracks_history.py
│   └── total_tracks_history.py
│
└── Spotify.pbix            

# ⚙️ Funcionalidades

- 🔄 Scraping de dados do [Kworb](https://kworb.net/spotify/)
- 🔗 Integração com a [API do Spotify](https://developer.spotify.com/)
- 📊 Geração de planilhas Excel com dados enriquecidos:
  - 🎶 Top músicas com imagens e álbuns
  - 🎤 Artistas com ouvintes mensais e imagem de perfil
  - 💿 Álbuns com capas
- 📈 Dashboard final no Power BI

## 🚀 Como executar

### 1. Clone o repositório - GitBash
git clone https://github.com/danieltorreess/ProjetoSpotify.git
cd ProjetoSpotify

# Criando ambiente virtual
python -m venv .venv
source .venv/bin/activate

# Pacotes necessários
pip install requests beautifulsoup4 pandas spotipy
pip install openpyxl
pip install tqdm
pip install python-dotenv

# Ou o requirements.txt
pip install -r requirements.txt

# Atualizando arquivo requirements.txt
pip freeze > requirements.txt

# Criar o .env na raiz
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret

# Executar os códigos
python src/top_artists.py
python src/top_albums.py
python src/top_tracks_daily.py
python src/top_tracks_history.py
python src/total_tracks_history.py
python src/spotify_api.py

# Configurando GitHub
git init
git add .
git commit -m "🎉 Projeto Spotify finalizado"
git remote add origin https://github.com/danieltorreess/ProjetoSpotify.git
git push -u origin main