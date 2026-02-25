import requests
import random
from tkinter import *


BASE_URL = "https://rickandmortyapi.com/api/character/1"

params = {
    "name": "Rick Sanchez",
    "status": "alive"
}

get = requests.get(url=BASE_URL, params=params)
response = get.json()
print(f"Имя персонажа: {response['name']}")
print(f"ID персонажа: {response['id']}")
print(f"Гендер персонажа: {response['gender']}")
print(f"Тип персонажа: {response['species']}")
print(f"Статус персонажа: {response['status']}")

# Допзадание

# base_url_dop = 'https://nekos.best/api/v2'
#
#
# root = Tk()
# root.title('Генератор картинок')
# root.geometry('500x500')
# btn = Button(root, text='Сгенерировать картинку')
# btn.place(relx=0.33, rely=0.8)
#
#
# root.mainloop()