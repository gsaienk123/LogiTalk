import threading
from datetime import datetime

from customtkinter import *
from PIL import Image

from login import run_login
from models import Message, User

ME, sock = run_login()
# Window setup:
window = CTk()
window.geometry("500x500")
window.title("LogiTalk - Chat")
window.resizable(False, False)


# Widgets:
image = CTkImage(
    dark_image=Image.open(r"C:\Users\Logika Teacher\Desktop\LogiTalk\send.png"),
    size=(20, 20),
)

frame_chat = CTkScrollableFrame(window)
frame_down = CTkFrame(window)
entry_msg = CTkEntry(frame_down, placeholder_text="Message")
button_send = CTkButton(frame_down, text="", width=50, image=image)


def show_message(msg: Message):
    frame_msg = CTkFrame(
        frame_chat,
        width=200,
        fg_color="pink" if msg.author.id != ME.id else "gray",
    )
    label_user = CTkLabel(
        frame_msg,
        text=msg.author.name,
        text_color="blue",
    )
    label_text = CTkLabel(frame_msg, text=msg.text)
    label_time = CTkLabel(frame_msg, text=msg.datetime)
    label_user.pack()
    label_text.pack()
    label_time.pack()
    frame_msg.pack(anchor="w" if msg.author.id != ME.id else "e")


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
