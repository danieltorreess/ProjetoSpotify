# Criando ambiente virtual
python -m venv .venv
source .venv/bin/activate

# Pacotes necessários
pip install requests beautifulsoup4 pandas spotipy
pip install openpyxl
pip install tqdm

# Atualizando arquivo requirements.txt
pip freeze > requirements.txt

# Estrutura inicial do projeto
📁 ProjetoSpotify 
├── 📁 .venv                         
├── 📁 data                        
│   ├── kworb_albums.xlsx  
│   ├── kworb_artistas.xlsx  
│   ├── kworb_tracks_history teste.xlsx  
│   ├── kworb_tracks_history.xlsx  
│   ├── kworb_tracks.xlsx  
│   ├── spotify_albums.xlsx  
│   ├── spotify_artistas.xlsx  
│   ├── spotify_tracks_history.xlsx  
│   └── spotify_tracks.xlsx  
├── 📁 Design                        
│   └── spotify.png  
├── 📄 README.md                      
├── 📄 requirements.txt             
├── 📄 spotify_api.py                
├── 📄 Spotify.pbix                  
├── 📄 top_albums.py                 
├── 📄 top_artists.py                  
├── 📄 top_tracks_daily.py           
├── 📄 top_tracks_history.py          
└── 📄 total_tracks_history.py