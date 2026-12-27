# Мои заметки (Django 5 / Лабораторная работа № 9)

Веб-приложение для ведения заметок на фреймворке Django.

## Функционал
* Публикация заметок с тегами (`django-taggit`) и пагинацией.
* Поиск по заголовкам и тексту заметок (`/notes/search/`).
* Подбор похожих заметок по пересечению тегов.
* Комментарии к заметкам и отправка ссылки по e-mail (console backend).
* Пользовательские шаблонные теги и поддержка Markdown.
* RSS-лента (`/notes/feed/`) и XML-карта сайта (`/sitemap.xml`).

## Установка и запуск
```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver