from downloader import download_audio
import yt_dlp
import re

def parse_url(text):
    bv = re.search(r"BV[0-9A-Za-z]{10}",text)
    if bv:
        return f"https://www.bilibili.com/video/{bv.group()}"
    return None
def main():
    text = input("请输入文本：")
    audio_format = input("请选择格式（mp3/m4a/wav）：")or "m4a"
    audio_format = audio_format.strip().lower()
    url =parse_url(text)

    if url is None:
        print("请输入正确的链接")
    else:
        try:
            result = download_audio(url,audio_format)
            print(f"下载完成：{result['title']}")
        except yt_dlp.utils.DownloadError as e :
            print(f"下载失败:{e}")
        except ValueError as e:
            print(f"输入错误：{e}")

if __name__ == "__main__":
    main()