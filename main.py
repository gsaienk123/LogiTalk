import threading
from datetime import datetime

from customtkinter import *
from PIL import Image

from login import run_login
from models import Message, User

ME, sock = run_login()

if ME is None or sock is None:
    exit()
# Window setup:
window = CTk()
window.geometry("500x500")
window.title("LogiTalk - Chat")
window.resizable(False, False)


# Widgets:
image = CTkImage(
    dark_image=Image.open(r"bt_send_light.png"),
    size=(20, 20),
)

frame_chat = CTkScrollableFrame(window)
frame_down = CTkFrame(window)
entry_msg = CTkEntry(frame_down, placeholder_text="Message")
button_send = CTkButton(frame_down, text="", width=50, image=image, fg_color="#2D53FF")


def show_message(msg: Message):
    frame_msg = CTkFrame(
        frame_chat,
        width=200,
        fg_color="#0022B8" if msg.author.id != ME.id else "#3D3D3D",
        border_color="#002FFF" if msg.author.id != ME.id else "#696969",
        border_width=2,
        
    )
    label_user = CTkLabel(
        frame_msg,
        text=msg.author.name[:20],
        text_color="#ffffff" if msg.author.id != ME.id else "#ffffff",
        font=("arial", 15, "bold"),
        height=15
    )
    label_text = CTkLabel(frame_msg, text=msg.text, wraplength=200, justify=LEFT)
    label_time = CTkLabel(frame_msg, text=msg.datetime, height=5)
    label_user.pack(anchor="w", padx=5, pady=(5,0))
    label_text.pack(anchor="w", padx=5)
    label_time.pack(anchor="e", padx=5, pady=(0,5))
    frame_msg.pack(anchor="w" if msg.author.id != ME.id else "e", pady=5)


    frame_chat.update_idletasks()
    frame_chat._parent_canvas.yview_moveto(1.0)

def send_message(event=None):
    text = entry_msg.get().strip()
    if not text:
        return
    entry_msg.delete(0, "end")

    msg = Message(ME, text)
    try:
        sock.sendall(msg.to_bytes())
        show_message(msg)
    except Exception:
        show_message(Message(User("Система"), "Помилка відправки: немає з'єднання"))


def receive_messages():
    buffer = ""
    while True:
        try:
            data = sock.recv(1024).decode("utf-8")
            if not data:
                break
            buffer += data
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                if line.strip():
                    msg = Message.from_json(line)
                    # window.after безпечно передає малювання у головний потік UI
                    window.after(10, show_message, msg)
        except Exception:
            break


button_send.configure(command=send_message)
entry_msg.bind("<Return>", send_message)
# Packing:
frame_chat.pack(fill="both", expand=True)
frame_down.pack(side="bottom", fill="x")
entry_msg.pack(side="left", fill="x", expand=True)
button_send.pack(side="right", padx=(5, 0))

threading.Thread(target=receive_messages, daemon=True).start()

# Start:
window.mainloop()
