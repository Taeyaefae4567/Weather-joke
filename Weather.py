import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time


def start_download():
    response = messagebox.askyesno("ยืนยัน", "คุณต้องการตรวจสภาพอากาศหรือไม่?")
    if response:
        threading.Thread(target=download_process).start()


def download_process():
    messagebox.showinfo("กำลังตรวจสภาพอากาศ", "ระบบจะเริ่มตรวจสภาพอากาศ...")

    progress_bar['value'] = 0
    download_button.config(state='disabled')

    for i in range(101):
        time.sleep(0.03)
        progress_bar['value'] = i
        progress_label.config(text=f"{i}%")
        progress_bar.update()
        progress_label.update()

    messagebox.showinfo("เสร็จสิ้น", "กูไม่รู้")  
    download_button.config(state='normal')

root = tk.Tk()
root.title("หน้าตรวจสภาพอากาศ")
root.geometry("400x300")

title_label = tk.Label(root, text="โปรแกรมตรวจสภาพอากาศ", font=("Arial", 16))
title_label.pack(pady=20)


download_button = tk.Button(root, text="เริ่มตรวจสภาพอากาศ", font=("Arial", 12), command=start_download)
download_button.pack(pady=10)

progress_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress_bar.pack(pady=10)

progress_label = tk.Label(root, text="0%", font=("Arial", 12))
progress_label.pack()

root.mainloop()
