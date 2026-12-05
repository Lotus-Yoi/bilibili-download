import yt_dlp
from pathlib import Path

DOWNLOAD_DIR = Path(__file__).parent/"download"
DOWNLOAD_DIR.mkdir(exist_ok=True)
MP3_QUALITY = "320"

def download_audio(url,audio_format = "m4a",progress_callback=None,conversion_callback=None):
    if audio_format not in ("mp3", "m4a","wav"):
        raise ValueError("不支持的音频格式")

    def progress_hook(d):
        if d["status"] == "downloading":
            downloaded = d.get("downloaded_bytes",0)
            total = d.get("total_bytes") or d.get("total_bytes_setimate")
            if total:
                percent = downloaded/total * 100

                if progress_callback:
                    progress_callback(percent)
        elif d["status"] == "finished":
            print("\n音频下载完成")

    def postprocessor_hook(d):
        if conversion_callback:
            if d["status"] == "started":
                conversion_callback("started")

            elif d["status"] == "finished":
                conversion_callback("finished")
    
    option={
    "outtmpl":str(DOWNLOAD_DIR/"%(title)s.%(ext)s"),
    "format":"bestaudio/best",
    # 优先下载最佳音频流，前面选择不可用再尝试后面的最佳可用格式
    "progress_hooks": [progress_hook],
    "noprogress": True,
    "noplaylist":True,
    }

    if audio_format in ("mp3", "wav"):
        processor = {
            "key": "FFmpegExtractAudio",
            "preferredcodec": audio_format,
        }

        # MP3 单独设置音质
        if audio_format == "mp3":
            processor["preferredquality"] = MP3_QUALITY
        option["postprocessors"] = [processor]

    option["postprocessor_hooks"] = [postprocessor_hook]
    
    with yt_dlp.YoutubeDL(option) as ydl:
        result = ydl.extract_info(url, download=True)
    return result

