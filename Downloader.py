#!/usr/bin/env python3
import yt_dlp
import os

def progress_hook(d):
    if d['status'] == 'downloading':
        p = d.get('_percent_str', '0%')
        print(f"Downloaden: {p}", end="\r")
    elif d['status'] == 'finished':
        print("\nDownload voltooid. Bezig met metadata en albumhoes...")

def download_muziek(url):
    base_dir = "Muziek"
    
    ydl_opts = {
        'format': 'bestaudio/best',
        
        # AANGEPASTE NAAMGEVING: Artiest - Titel.mp3
        # %(artist,uploader|Onbekend)s probeert eerst de artiest, dan de uploader, anders 'Onbekend'
        'outtmpl': f'{base_dir}/%(playlist_title|Enkele_Nummers)s/%(artist,uploader|Onbekend)s - %(title)s.%(ext)s',
        
        'writethumbnail': True,
        'add_metadata': True,
        
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            },
            {
                'key': 'EmbedThumbnail',
            },
            {
                'key': 'FFmpegMetadata',
                'add_metadata': True,
            },
        ],
        
        'postprocessor_args': [
            '-id3v2_version', '3',
        ],
        
        'noplaylist': False,
        'ignoreerrors': True,
        'geo_bypass': True,
        'progress_hooks': [progress_hook],
        'quiet': False,
    }

    try:
        if not os.path.exists(base_dir):
            os.makedirs(base_dir)
            
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\nSucces! Bestanden staan in '{base_dir}'.")
    except Exception as e:
        print(f"\nFout: {e}")

if __name__ == "__main__":
    link = input("Plak de YouTube Music link: ").strip()
    if link:
        download_muziek(link)