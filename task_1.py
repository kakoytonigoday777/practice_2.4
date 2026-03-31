import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from io import BytesIO

API_KEY = 'b710ee6890540dce699c5db6c536f13e'

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return response.json()

def update_weather():
    city = entry.get()
    data = get_weather(city)
    if data.get('cod') == 200:
        temp = data['main']['temp']
        weather_desc = data['weather'][0]['description']
        icon_code = data['weather'][0]['icon']
        temperature_label.config(text=f"{city}: {temp}°C, {weather_desc}")
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_image = Image.open(BytesIO(icon_response.content))
        icon_photo = ImageTk.PhotoImage(icon_image)
        weather_icon.config(image=icon_photo)
        weather_icon.image = icon_photo
    else:
        error_message = data.get('message', 'Ошибка API')
        messagebox.showerror("Ошибка", f"{error_message.capitalize()}.")

root = tk.Tk()
root.title("Погода в городе")
root.geometry("300x200")
entry = tk.Entry(root, width=20)
entry.pack(pady=10)
entry.insert(0, "Введите город")
button = tk.Button(root, text="Показать погоду", command=update_weather)
button.pack()
temperature_label = tk.Label(root, text="", font=("Arial", 12))
temperature_label.pack(pady=10)
weather_icon = tk.Label(root)
weather_icon.pack()
root.mainloop()