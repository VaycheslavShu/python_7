import requests

from constants.py import URL


def get_first_five_posts():
    """Получает первые 5 постов из JSONPlaceholder
    и выводит их заголовки и тела."""
    url = URL

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()

        for post in posts[:5]:
            print(f"ID: {post['id']}")
            print(f"Заголовок: {post['title']}")
            print(f"Тело: {post['body']}")
            print("-" * 60)

    except requests.exceptions.RequestException as e:
        print(f"Ошибка выполнения запроса: {e}")


if __name__ == "__main__":
    get_first_five_posts()
