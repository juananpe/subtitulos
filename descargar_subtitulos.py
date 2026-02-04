#!/usr/bin/env python3
"""
Script mínimo para descargar subtítulos de YouTube usando yt-dlp
Uso: python descargar_subtitulos.py <URL_del_video>
"""

import sys
import yt_dlp

def descargar_subtitulos(url):
    ydl_opts = {
        'skip_download': True,  # No descargar el video
        'writesubtitles': True,  # Descargar subtítulos
        'writeautomaticsub': True,  # Incluir subtítulos automáticos si no hay manuales
        'subtitleslangs': ['es'],  # Idiomas preferidos
        'subtitlesformat': 'srt',  # Formato de subtítulos
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python descargar_subtitulos.py <URL_del_video>")
        sys.exit(1)
    
    url_video = sys.argv[1]
    descargar_subtitulos(url_video)
