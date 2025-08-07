import pyautogui
import tkinter as tk
from tkinter import messagebox
import threading
import time
import random
import mouse

# ฟังก์ชันสำหรับโพสต์ข้อความลงแชท
def post_trade_cycle(message, start_channel, end_channel, min_interval, max_interval, use_th, use_en):
    current_channel = start_channel
    first_round = True
    use_both = use_th and use_en
    next_lang = 'th' if use_th else 'en'

    while posting_flag.get():
        if use_both:
            lang = next_lang
            next_lang = 'en' if next_lang == 'th' else 'th'
        elif use_th:
            lang = 'th'
        elif use_en:
            lang = 'en'
        else:
            break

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

        print(f"[โพสต์]: ห้อง {current_channel} ({lang})")
        time.sleep(0.5)

        if not use_both or next_lang == 'th':
            current_channel += 1
            if current_channel > end_channel:
                current_channel = start_channel
                first_round = False

        wait_time = random.uniform(min_interval, max_interval)
        print(f"รอ {wait_time:.1f} วินาที...")
        time.sleep(wait_time)

# เริ่มโพสต์
def start_posting():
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
    if not th_var.get() and not en_var.get():
        messagebox.showwarning("คำเตือน", "กรุณาเลือกอย่างน้อยหนึ่งภาษา (TH หรือ EN)")
        return

    messagebox.showinfo("เริ่มทำงาน", "กรุณาสลับไปที่หน้าจอเกมใน 5 วินาที...")
    time.sleep(5)

    posting_flag.set(True)
    thread = threading.Thread(
        target=post_trade_cycle,
        args=(msg, start_channel, end_channel, min_interval, max_interval, th_var.get(), en_var.get()),
        daemon=True
    )
    thread.start()

# หยุดโพสต์
def stop_posting():
    posting_flag.set(False)

# สลับโพสต์ด้วย Mouse Button 4
def mouse_toggle_listener():
    mouse_was_pressed = False
    while True:
        if mouse.is_pressed(button='x_button2'):
            if not mouse_was_pressed:
                if not posting_flag.get():
                    print("🟢 เริ่มโพสต์")
                    start_posting()
                else:
                    print("🔴 หยุดโพสต์")
                    stop_posting()
                mouse_was_pressed = True
        else:
            mouse_was_pressed = False
        time.sleep(0.1)

# เริ่มเธรดสำหรับตรวจจับเมาส์
mouse_thread = threading.Thread(target=mouse_toggle_listener, daemon=True)
mouse_thread.start()

# ---------- GUI ----------
root = tk.Tk()
root.title("PoE2 Trade Poster (TH/EN Toggle)")

tk.Label(root, text="ข้อความที่ต้องการโพสต์:").pack()
message_entry = tk.Entry(root, width=90)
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
min_interval_entry.insert(0, "1.5")

tk.Label(frame_intervals, text="เวลารอสูงสุด (วินาที):").grid(row=0, column=2)
max_interval_entry = tk.Entry(frame_intervals, width=5)
max_interval_entry.grid(row=0, column=3)
max_interval_entry.insert(0, "1.5")

lang_frame = tk.Frame(root)
lang_frame.pack(pady=5)

th_var = tk.BooleanVar(value=True)
en_var = tk.BooleanVar(value=True)
tk.Checkbutton(lang_frame, text="โพสต์ห้อง TH", variable=th_var).pack(side=tk.LEFT)
tk.Checkbutton(lang_frame, text="โพสต์ห้อง EN", variable=en_var).pack(side=tk.LEFT)

posting_flag = tk.BooleanVar(value=False)

tk.Button(root, text="เริ่มโพสต์", command=start_posting, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="หยุดโพสต์", command=stop_posting, bg="red", fg="white").pack(pady=5)

tk.Label(root, text="* ใช้ปุ่มเมาส์ข้าง (Mouse Button 4) เพื่อเปิด/ปิดการโพสต์\n* เลือก TH / EN หรือทั้งคู่เพื่อสลับโพสต์อัตโนมัติ").pack(pady=10)

root.mainloop()
