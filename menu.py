from customtkinter import *
from pygame import mixer

set_appearance_mode("dark")

music_volume = 0.5

mixer.init()
mixer.music.load('song/0cc79e43a41cbe1.mp3')
mixer.music.set_volume(music_volume)
mixer.music.play(-1)

app = CTk()
app.geometry("800x620")
app.title("ping pong launcher")
app.configure(fg_color="#2b2d30")

player_name = "Player"
server_port = 8080
server_host = "localhost"
is_started = False


def start_game():
    global player_name, server_port, server_host, is_started
    player_name = name_entry.get().strip() or "Player"
    server_host = host_entry.get().strip() or "localhost"
    port_text = port_entry.get().strip()
    server_port = int(port_text) if port_text.isdigit() else 8080
    is_started = True
    app.withdraw()
    app.quit()


def volume_down():
    global music_volume
    music_volume = max(0.0, round(music_volume - 0.1, 1))
    vol_label.configure(text=f"Гучність: {int(music_volume * 100)}%")
    mixer.music.set_volume(music_volume)


def volume_up():
    global music_volume
    music_volume = min(1.0, round(music_volume + 0.1, 1))
    vol_label.configure(text=f"Гучність: {int(music_volume * 100)}%")
    mixer.music.set_volume(music_volume)


label = CTkLabel(app, text="PingPong.GAME", font=("Arial", 28, "bold"), text_color="#38bdf8")
label.pack(pady=(25, 15))

name_entry = CTkEntry(app, placeholder_text="ведіть своє імя", width=400, height=45)
name_entry.pack(pady=10)

port_entry = CTkEntry(app, placeholder_text="ведіть порт сервера", width=400, height=45)
port_entry.pack(pady=10)

host_entry = CTkEntry(app, placeholder_text="введіть хост сервера", width=400, height=45)
host_entry.pack(pady=10)

button = CTkButton(app, text="вхід", width=400, height=50, font=("Arial", 16, "bold"), command=start_game)
button.pack(pady=(25, 15))

sound_frame = CTkFrame(app, fg_color="transparent")
sound_frame.pack(pady=15)

btn_minus = CTkButton(sound_frame, text="-", width=50, height=40, command=volume_down)
btn_minus.pack(side="left", padx=10)

vol_label = CTkLabel(sound_frame, text=f"Гучність: {int(music_volume * 100)}%", font=("Arial", 18), text_color="white", width=150)
vol_label.pack(side="left", padx=10)

btn_plus = CTkButton(sound_frame, text="+", width=50, height=40, command=volume_up)
btn_plus.pack(side="left", padx=10)

app.mainloop()
