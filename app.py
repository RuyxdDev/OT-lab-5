from flask import Flask, render_template_string
import os

app = Flask(__name__)

# HTML шаблон для главной страницы
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Тестовое приложение Heroku</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        }
        h1 {
            text-align: center;
            margin-bottom: 30px;
        }
        .info {
            background: rgba(255, 255, 255, 0.2);
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
        }
        .info-item {
            margin: 10px 0;
            font-size: 16px;
        }
        .button {
            display: inline-block;
            padding: 10px 20px;
            background: rgba(255, 255, 255, 0.3);
            color: white;
            text-decoration: none;
            border-radius: 5px;
            margin: 10px 5px;
            transition: background 0.3s;
        }
        .button:hover {
            background: rgba(255, 255, 255, 0.5);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Тестовое приложение на Heroku</h1>
        <div class="info">
            <div class="info-item"><strong>Статус:</strong> Приложение успешно развернуто!</div>
            <div class="info-item"><strong>Платформа:</strong> Heroku PaaS</div>
            <div class="info-item"><strong>Язык:</strong> Python</div>
            <div class="info-item"><strong>Фреймворк:</strong> Flask</div>
            <div class="info-item"><strong>Версия Python:</strong> {{ python_version }}</div>
            <div class="info-item"><strong>Dyno ID:</strong> {{ dyno_id }}</div>
        </div>
        <div style="text-align: center; margin-top: 30px;">
            <a href="/about" class="button">О приложении</a>
            <a href="/info" class="button">Системная информация</a>
        </div>
    </div>
</body>
</html>
"""

ABOUT_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>О приложении</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        .button {
            display: inline-block;
            padding: 10px 20px;
            background: rgba(255, 255, 255, 0.3);
            color: white;
            text-decoration: none;
            border-radius: 5px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>О приложении</h1>
        <p>Это тестовое приложение создано в рамках лабораторной работы по облачным технологиям.</p>
        <p><strong>Цель работы:</strong> Ознакомиться с моделью PaaS на примере Heroku и развернуть приложение в облаке.</p>
        <p><strong>Технологии:</strong></p>
        <ul>
            <li>Python</li>
            <li>Flask</li>
            <li>Heroku PaaS</li>
            <li>Git для контроля версий</li>
        </ul>
        <a href="/" class="button">Вернуться на главную</a>
    </div>
</body>
</html>
"""

INFO_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Системная информация</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        .info-item {
            margin: 15px 0;
            padding: 10px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 5px;
        }
        .button {
            display: inline-block;
            padding: 10px 20px;
            background: rgba(255, 255, 255, 0.3);
            color: white;
            text-decoration: none;
            border-radius: 5px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Системная информация</h1>
        <div class="info-item"><strong>Порт:</strong> {{ port }}</div>
        <div class="info-item"><strong>Окружение:</strong> {{ environment }}</div>
        <div class="info-item"><strong>Dyno:</strong> {{ dyno }}</div>
        <div class="info-item"><strong>Время запуска:</strong> {{ timestamp }}</div>
        <a href="/" class="button">Вернуться на главную</a>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    import sys
    import socket
    python_version = sys.version.split()[0]
    dyno_id = os.environ.get('DYNO', 'local')
    return render_template_string(HTML_TEMPLATE, 
                                 python_version=python_version,
                                 dyno_id=dyno_id)

@app.route('/about')
def about():
    return render_template_string(ABOUT_TEMPLATE)

@app.route('/info')
def info():
    from datetime import datetime
    port = os.environ.get('PORT', '5000')
    environment = os.environ.get('ENV', 'development')
    dyno = os.environ.get('DYNO', 'local')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return render_template_string(INFO_TEMPLATE,
                                 port=port,
                                 environment=environment,
                                 dyno=dyno,
                                 timestamp=timestamp)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

