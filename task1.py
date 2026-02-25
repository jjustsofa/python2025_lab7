import requests



# Задание 1
API_KEY = 'aa7f8bf35f4eb5c895d53d2cc08f2a45'

def get_weather(city_name, api_key):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric',
        'lang': 'ru'
    }

    response = requests.get(url=base_url, params=params)
    response = response.json()
    return response


city_name = input("Введите название города:")
weather = get_weather(city_name, API_KEY)
print(
    f"Погода: {weather['main']['temp']}°C\nВлажность: {weather['main']['humidity']}%\nДавление: {weather['main']['pressure']}гПа")
