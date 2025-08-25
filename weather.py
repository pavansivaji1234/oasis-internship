import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from io import BytesIO

API_KEY = "874ff5e6e683e582d26890b20cebfc5c"  # Replace with your API key

def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            result_label.config(text="City not found.")
            icon_label.config(image="")
            return

        name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        icon_code = data["weather"][0]["icon"]

        result = f"{name}, {country}\nTemperature: {temp}°C\nCondition: {weather.title()}"
        result_label.config(text=result)

        # Display icon
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_image = Image.open(BytesIO(icon_response.content))
        icon_photo = ImageTk.PhotoImage(icon_image)
        icon_label.config(image=icon_photo)
        icon_label.image = icon_photo

    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch data: {e}")

# UI Setup
root = tk.Tk()
root.title("Weather App")
root.geometry("300x400")
root.config(bg="#add8e6")

city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=20)

search_btn = tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 12))
search_btn.pack(pady=10)

icon_label = tk.Label(root, bg="#add8e6")
icon_label.pack()

result_label = tk.Label(root, font=("Arial", 12), bg="#add8e6")
result_label.pack(pady=10)

root.mainloop()