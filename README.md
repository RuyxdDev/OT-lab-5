# Лабораторная работа 5 - Развертывание приложения на Heroku

## Описание
Тестовое веб-приложение на Python (Flask) для развертывания на платформе Heroku.

## Структура проекта
- `app.py` - основное приложение Flask
- `requirements.txt` - зависимости Python
- `Procfile` - конфигурация для Heroku
- `runtime.txt` - версия Python

## Инструкция по развертыванию на Heroku

### 1. Регистрация в Heroku
1. Перейдите на сайт [Heroku](https://www.heroku.com/)
2. Зарегистрируйте новый аккаунт
3. Подтвердите email

### 2. Установка Heroku CLI
1. Скачайте и установите [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Проверьте установку: `heroku --version`

### 3. Инициализация Git репозитория
```bash
git init
git add .
git commit -m "Initial commit"
```

### 4. Вход в Heroku
```bash
heroku login
```

### 5. Создание приложения на Heroku
```bash
heroku create имя-вашего-приложения
```
Например: `heroku create my-test-app`

### 6. Развертывание приложения
```bash
git push heroku main
```
Или если используете ветку master:
```bash
git push heroku master
```

### 7. Открытие приложения
```bash
heroku open
```

### 8. Просмотр логов
```bash
heroku logs --tail
```

## Внесение изменений и повторное развертывание

1. Внесите изменения в код (например, в `app.py`)
2. Добавьте изменения в Git:
```bash
git add .
git commit -m "Описание изменений"
```
3. Задеплойте обновленную версию:
```bash
git push heroku main
```

## Полезные команды Heroku

- `heroku apps` - список ваших приложений
- `heroku info` - информация о текущем приложении
- `heroku ps` - информация о запущенных процессах (dynos)
- `heroku config` - переменные окружения
- `heroku restart` - перезапуск приложения
- `heroku logs --tail` - просмотр логов в реальном времени

## Локальный запуск

Для запуска приложения локально:
```bash
pip install -r requirements.txt
python app.py
```

Приложение будет доступно по адресу: http://localhost:5000

## Контрольные вопросы

1. Почему методология гибкой разработки ПО становится все более популярной?
2. В чем преимущества использования PaaS-решений по сравнению с IaaS для развертывания своего ПО?
3. Для чего необходимы команды add, commit, push в Git?
4. В чем преимущества использования Heroku по сравнению с локальным окружением?

