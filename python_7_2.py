import os
import requests

from dotenv import load_dotenv

from constants import BASE_URL

load_dotenv() 
api_key = os.getenv("OPENWEATHER_API_KEY")



def get_weather(city: str) -> None:
    """Запрашивает данные о погоде для указанного города 
    и выводит температуру и описание."""

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
        "lang": "ru",
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]

        print(
            f"\nПогода в городе: {data['name']}, {data['sys']['country']}"
        )
        print(
            f"Температура: {temperature} °C (ощущается как {feels_like} °C)"
        )
        print(f"Описание: {description}")

    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            print(f"Город '{city}' не найден. Проверьте название.")
        elif response.status_code == 401:
            print("Ошибка авторизации: неверный API-ключ.")
        else:
            print(f"HTTP-ошибка: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка выполнения запроса: {e}")
    except KeyError as e:
        print(f"Неожиданный формат ответа API, отсутствует ключ: {e}")


if __name__ == "__main__":
    city = input("Введите название города: ").strip()
    if city:
        get_weather(city)
    else:
        print("Название города не может быть пустым!")