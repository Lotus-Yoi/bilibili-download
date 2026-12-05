import tkinter as tk
from tkinter import ttk
from main import parse_url
import threading
from downloader import download_audio
import queue

result_q = queue.Queue()
root = tk.Tk()

root.title("音频下载器")
root.geometry("500x300")

url_entry = tk.Entry(root,width=50)
url_entry.pack(pady=20)

progress_bar = ttk.Progressbar(
    root,
    length=400,
    maximum=100
)
progress_bar.pack(pady=20)

progress_text = tk.StringVar(value="0.0%")

progress_label = tk.Label(
    root,
    textvariable=progress_text
)
progress_label.pack()

conversion_label = tk.Label(
    root,
    text="等待转换..."
)
conversion_label.pack(pady=5)

conversion_bar = ttk.Progressbar(
    root,
    length=400,
    mode="indeterminate"
)
conversion_bar.pack(pady=10)

def send_progress(percent):
    result_q.put(("progress", percent))

def send_conversion_status(status):
    result_q.put(("conversion", status))

def download_task(url):
    try:
        result = download_audio(
            url,
            progress_callback=send_progress,
            conversion_callback=send_conversion_status
            )
        result_q.put(("success",result))

    except Exception as e:
        print("工作线程捕获异常：", repr(e))
        result_q.put(("error",str(e)))
    

def start_download():
    text = url_entry.get()
    url = parse_url(text)

    if url is None:
        print("请输入正确的链接")
        return

    thread = threading.Thread(
        target = download_task,
        # 新线程执行哪个函数
        args=(url,)
        # 要求是一个元组
    )

    thread.start()
    # 启动线程,启动新的执行线程，不需要等待当前线程任务结束
    # 写在函数里正好创建线程以后就启动
def check_queue():
# 定期检查有没有新消息
    while True:
        try:
            status,data = result_q.get_nowait()
        except queue.Empty:
            break

        if status=="success":
            print(f"下载完成：{data['title']}")

        elif status == "progress":
            progress_bar["value"] = data
        elif status == "conversion":

            if data == "started":
                conversion_label.config(text="正在转换 MP3...")
                conversion_bar.start(10)

            elif data == "finished":
                conversion_bar.stop()
                conversion_bar["value"] = 100
                conversion_label.config(text="转换完成！")

        elif status=="error":
            conversion_bar.stop()
            conversion_label.config(text="处理失败")
            print(f"下载失败：{data}")

    root.after(100, check_queue)

button = tk.Button(root,text="开始下载",command=start_download)
button.pack()

root.after(100, check_queue)
root.mainloop()