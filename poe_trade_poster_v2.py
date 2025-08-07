import pyautogui
import tkinter as tk
from tkinter import messagebox
import threading
import time
import random
import mouse

def post_trade_cycle(message, start_channel, end_channel, min_interval, max_interval, languages):
    while posting_flag:
        for lang in languages:
            current_channel = start_channel
            first_round = True
            while current_channel <= end_channel and posting_flag:
                pyautogui.press('enter')
                pyautogui.write(f"/trade {current_channel} {lang}")
                pyautogui.press('enter')
                time.sleep(0.2)

                if first_round:
                    pyautogui.press('enter')
                    pyautogui.write(message)
                    pyautogui.press('enter')
                else:
                    pyautogui.press('enter')
                    pyautogui.press('up')
                    pyautogui.press('up')
                    pyautogui.press('enter')

                print(f"[โพสต์]: ห้อง {current_channel} ({lang.upper()})")
                time.sleep(0.5)

                current_channel += 1
                first_round = False

                wait_time = random.uniform(min_interval, max_interval)
                print(f"รอ {wait_time:.1f} วินาที...")
                time.sleep(wait_time)

def start_posting():
    global posting_flag
    msg = message_entry.get().strip()
    try:
        min_interval = float(min_interval_entry.get())
        max_interval = float(max_interval_entry.get())
        start_channel = int(start_channel_entry.get())
        end_channel = int(end_channel_entry.get())
    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกข้อมูลตัวเลขให้ถูกต้อง")
        return

    if start_channel > end_channel:
        messagebox.showerror("ข้อผิดพลาด", "ห้องเริ่มต้องน้อยกว่าหรือเท่ากับห้องสิ้นสุด")
        return
    if not msg:
        messagebox.showwarning("คำเตือน", "กรุณากรอกข้อความที่จะโพสต์")
        return

    selected_languages = []
    if lang_th.get():
        selected_languages.append("th")
    if lang_en.get():
        selected_languages.append("en")

    if not selected_languages:
        messagebox.showwarning("คำเตือน", "กรุณาเลือกอย่างน้อยหนึ่งภาษา (TH หรือ EN)")
        return

    # ✅ แสดงกล่องแจ้งเตือนก่อนเริ่ม
    messagebox.showinfo("เริ่มทำงาน", "กรุณาสลับไปที่หน้าจอเกมภายใน 5 วินาที...")
    time.sleep(5)

    posting_flag = True

    thread = threading.Thread(
        target=post_trade_cycle,
        args=(msg, start_channel, end_channel, min_interval, max_interval, selected_languages),
        daemon=True
    )
    thread.start()

def stop_posting():
    global posting_flag
    posting_flag = False

def mouse_toggle_listener():
    mouse_was_pressed = False
    while True:
        if mouse.is_pressed(button='x_button2'):
            if not mouse_was_pressed:
                if not posting_flag:
                    print("🟢 เริ่มโพสต์")
                    start_posting()
                else:
                    print("🔴 หยุดโพสต์")
                    stop_posting()
                mouse_was_pressed = True
        else:
            mouse_was_pressed = False
        time.sleep(0.1)

posting_flag = False

mouse_thread = threading.Thread(target=mouse_toggle_listener, daemon=True)
mouse_thread.start()

# ------------------------- GUI -------------------------
root = tk.Tk()
root.title("PoE2 Trade Poster (TH/EN Language Toggle)")

tk.Label(root, text="ข้อความที่ต้องการโพสต์:").pack()
message_entry = tk.Entry(root, width=70)
message_entry.pack()
message_entry.insert(0, "WTB Stellar Amulet (white) = 100Ex/Each | Breach ring Lv.82 (white) = 50Ex/Each | Heavy Belt (white) =10Ex/Each | Logbook(79-80) = 50Ex/Each | Map T15 (white) = 10Ex/Each // Whisper pls")

frame_channels = tk.Frame(root)
frame_channels.pack(pady=5)

tk.Label(frame_channels, text="ห้องเริ่ม:").grid(row=0, column=0)
start_channel_entry = tk.Entry(frame_channels, width=5)
start_channel_entry.grid(row=0, column=1)
start_channel_entry.insert(0, "1")

tk.Label(frame_channels, text="ห้องสิ้นสุด:").grid(row=0, column=2)
end_channel_entry = tk.Entry(frame_channels, width=5)
end_channel_entry.grid(row=0, column=3)
end_channel_entry.insert(0, "20")

frame_intervals = tk.Frame(root)
frame_intervals.pack(pady=5)

tk.Label(frame_intervals, text="เวลารอขั้นต่ำ (วินาที):").grid(row=0, column=0)
min_interval_entry = tk.Entry(frame_intervals, width=5)
min_interval_entry.grid(row=0, column=1)
min_interval_entry.insert(0, "2")

tk.Label(frame_intervals, text="เวลารอสูงสุด (วินาที):").grid(row=0, column=2)
max_interval_entry = tk.Entry(frame_intervals, width=5)
max_interval_entry.grid(row=0, column=3)
max_interval_entry.insert(0, "2")

# ✅ ภาษา: TH / EN
lang_th = tk.BooleanVar(value=True)
lang_en = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="โพสต์ภาษาไทย (TH)", variable=lang_th).pack()
tk.Checkbutton(root, text="โพสต์ภาษาอังกฤษ (EN)", variable=lang_en).pack()

tk.Button(root, text="เริ่มโพสต์", command=start_posting, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="หยุดโพสต์", command=stop_posting, bg="red", fg="white").pack(pady=5)

tk.Label(root, text="* ใช้ ↑ 2 ครั้งหลังจากรอบแรก\n* ใช้ Mouse Button 4 เพื่อเริ่ม/หยุดโพสต์\n* เลือกภาษา TH/EN ได้พร้อมกัน").pack(pady=10)

root.mainloop()
