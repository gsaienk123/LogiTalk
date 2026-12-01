import socket

from customtkinter import *
from PIL import Image

from models import User


def run_login():
    result = {"user": None, "sock": None}
    # Window setup:
    window = CTk()
    window.geometry("300x500")
    window.title("LogiTalk - Login")
    window.resizable(False, False)

    # Assets:
    asset_logo = Image.open(r"logo.png")

    # Widgets:
    label_main = CTkLabel(
        window, text="LogiTalk. Авторизація", font=("Arial", 20, "bold")
    )
    image_logo = CTkImage(
        light_image=asset_logo, dark_image=asset_logo, size=(200, 200)
    )
    label_logo = CTkLabel(window, text="", image=image_logo, width=200, height=200)
    entry_user = CTkEntry(window, placeholder_text="Nickname", width=220)
    entry_host = CTkEntry(window, placeholder_text="Host", width=220)
    entry_port = CTkEntry(window, placeholder_text="Port", width=220)
    button_login = CTkButton(window, text="Увійти", width=220)
    label_status = CTkLabel(window, text="", font=("Arial", 12), text_color="red")

    # Functionality:
    def login():
        user_value = entry_user.get()
        host_value = entry_host.get()
        port_value = entry_port.get()
        error_msg = ""

        if user_value == "":
            error_msg = "Нікнейм не може бути порожнім!"
        elif host_value == "":
            error_msg = "Хост не може бути порожнім!"
        elif port_value == "" or not port_value.isdigit():
            error_msg = "Порт має бути числом!"

        if error_msg:
            label_status.configure(text=error_msg)
            return label_status.pack()

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3.0)
            sock.connect((host_value, int(port_value)))
            sock.settimeout(None)

            result["user"] = User(user_value)
            result["sock"] = sock
            window.destroy()
        except:
            label_status.configure(text="Не вдалося!")

    button_login.configure(command=login)

    # Packing:
    label_main.pack(pady=10)
    label_logo.pack(pady=10)
    entry_user.pack(pady=10)
    entry_host.pack(pady=10)
    entry_port.pack(pady=10)
    button_login.pack(pady=10)
    label_status.pack()

    window.mainloop()
    return result["user"], result["sock"]
