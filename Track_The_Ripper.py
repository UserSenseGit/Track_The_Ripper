#!/usr/bin/env python3
import yt_dlp
import os

def progress_hook(d):
    """Geeft visuele feedback in de terminal tijdens het downloaden."""
    if d['status'] == 'downloading':
        p = d.get('_percent_str', '0%')
        s = d.get('_speed_str', 'N/B')
        print(f"Downloaden: {p} | Snelheid: {s}", end="\r")
    elif d['status'] == 'finished':
        print("\nDownload voltooid. Metadata en albumhoes inbakken...")

def download_muziek(url):
    # Automatisch pad naar je persoonlijke Music map op Fedora
    # Dit werkt voor zowel ~/Music als de vertaalde ~/Muziek map
    base_dir = os.path.expanduser('~/Muziek')
    
    ydl_opts = {
        # Beste audiokwaliteit (320kbps)
        'format': 'bestaudio/best',
        
        # Mappenstructuur: ~/Music/Naam_Playlist/Artiest - Titel.mp3
        # Als het geen playlist is, wordt de submap 'Enkele_Nummers'
        'outtmpl': f'{base_dir}/%(playlist_title|Enkele_Nummers)s/%(artist,uploader|Onbekend)s - %(title)s.%(ext)s',
        
        # Albumhoes en Metadata instellingen
        'writethumbnail': True,       # Download de afbeelding van elk nummer
        'add_metadata': True,         # Schrijft metadata naar het bestand
        
        # Playlist en Foutafhandeling
        'noplaylist': False,          # Download de hele lijst bij een playlist-link
        'ignoreerrors': True,         # Ga door naar het volgende nummer bij fouten
        'geo_bypass': True,           # Omzeil regio-beperkingen
        
        # Bewerkingen achteraf (Post-processing)
        'postprocessors': [
            {
                # Stap 1: Omzetten naar MP3 op 320kbps
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            },
            {
                # Stap 2: Individuele albumhoes in de MP3 plakken
                'key': 'EmbedThumbnail',
            },
            {
                # Stap 3: Alle metadata (Artiest, Album, Jaar) toevoegen
                'key': 'FFmpegMetadata',
                'add_metadata': True,
            },
        ],
        
        # Gebruik ID3v2.3 voor de beste compatibiliteit met databases en spelers
        'postprocessor_args': [
            '-id3v2_version', '3',
        ],
        
        # Terminal feedback
        'progress_hooks': [progress_hook],
        'quiet': False,
        'no_warnings': False,
    }

    try:
        # Map aanmaken in je home-folder als deze nog niet bestaat
        if not os.path.exists(base_dir):
            os.makedirs(base_dir)
            
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starten met verwerken naar {base_dir}...")
            ydl.download([url])
        print(f"\nKlaar! Je muziek staat nu in je systeemmap: {base_dir}")
    except Exception as e:
        print(f"\nEr is een kritieke fout opgetreden: {e}")

if __name__ == "__main__":
    print("--- YouTube Music Database Downloader (320kbps) ---")
    link = input("Plak de URL (Video of Playlist): ").strip()
    
    if link:
        download_muziek(link)
    else:
        print("Geen geldige URL ingevoerd.")