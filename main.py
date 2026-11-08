import yt_dlp
from pathlib import Path

DOWNLOAD_DIR = Path("download")
DOWNLOAD_DIR.mkdir(exist_ok=True)

option={
    "outtmpl":str(DOWNLOAD_DIR/"%(title)s.%(ext)s"),
    "format":"bestaudio/best",
    "noplaylist":True,
    "postprocessors":[{
    "key": "FFmpegExtractAudio",
    "preferredcodec": "mp3",
    "preferredquality": "320",
    }]
}

with yt_dlp.YoutubeDL(option) as ydl:
    url = input("请输入视频链接：")
    result = ydl.extract_info(url, download=True)