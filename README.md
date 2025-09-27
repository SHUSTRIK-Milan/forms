Forms - это асинхронное web-приложение, которое является упрощенным аналогом бэкенда [Яндекс Форм](https://cloud.yandex.ru/services/forms).

# Установка и запуск
1. Клонирование репозитория
   ```bash
   git clone https://github.com/SHUSTRIK-Milan/forms.git
   cd forms
   ```
	## Настройка переменных окружения (.env)
	```bash
	cp .env.example .env   # Linux
	copy .env.example .env # Windows
	```
	Скопируйте `.env.example` и заполните внутри него свои данные
2. Запуск сервера с помощью Docker-контейнера
   ```bash
   docker-compose up --build
   ```
После запуска сервер доступен по адресу http://localhost:8000 

# Тестирование
1. [Postman-коллекция](https://www.postman.com/telecoms-physicist-43507707/workspace/shustrik/collection/16509283-de6d2384-84b2-49bc-ad1e-ab99a72a2292?action=share&creator=16509283)
2. Тестирование через http://localhost:8000/docs

# От разработчика
Это моё первое web-приложение с использованием FastAPI и первая работа с docker
