import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests
from io import BytesIO
import threading

class AnimalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Коты и Собаки")
        self.image_label = ttk.Label(root)
        self.image_label.pack(pady=10)

        button_frame = ttk.Frame(root)
        button_frame.pack()

        self.cat_button = ttk.Button(button_frame, text="Получить кота", command=self.get_cat)
        self.cat_button.pack(side="left", padx=5)

        self.dog_button = ttk.Button(button_frame, text="Получить собаку", command=self.get_dog)
        self.dog_button.pack(side="left", padx=5)

    def get_cat(self):
        url = "https://api.thecatapi.com/v1/images/search"
        threading.Thread(target=self.fetch_cat_image, args=(url,)).start()

    def fetch_cat_image(self, url):
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            image_url = data[0]["url"]
            self.show_image(image_url)
        except Exception as e:
            self.show_error(f"Ошибка при получении кота: {e}")

    def get_dog(self):
        url = "https://dog.ceo/api/breeds/image/random"
        threading.Thread(target=self.fetch_dog_image, args=(url,)).start()

    def fetch_dog_image(self, url):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            image_url = data["message"]
            self.show_image(image_url)
        except Exception as e:
            self.show_error(f"Ошибка при получении собаки: {e}")

    def show_image(self, url):
        def load_image():
            try:
                response = requests.get(url)
                response.raise_for_status()
                img_data = response.content
                image = Image.open(BytesIO(img_data))
                image = image.resize((400, 300), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                self.root.after(0, lambda: self.update_image(photo))
            except Exception as e:
                self.root.after(0, lambda: self.show_error(f"Ошибка при показе изображения: {e}"))

        threading.Thread(target=load_image).start()

    def update_image(self, photo):
        self.image_label.config(image=photo)
        self.image_label.image = photo

    def show_error(self, message):
        def create_error():
            error_window = tk.Toplevel(self.root)
            error_window.title("Ошибка")
            ttk.Label(error_window, text=message).pack(padx=10, pady=10)
            ttk.Button(error_window, text="Ок", command=error_window.destroy).pack(pady=5)
        self.root.after(0, create_error)

if __name__ == "__main__":
    root = tk.Tk()
    app = AnimalApp(root)
    root.mainloop()