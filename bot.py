from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__)

# Простая команда для проверки, что бот жив
@app.route('/')
def index():
    return "Бот работает! Мини-приложение доступно по адресу /app"

# Отдаём HTML-страницу мини-приложения
@app.route('/app')
def mini_app():
    return send_from_directory('.', 'index.html')

# Обработка данных из мини-приложения (если нужно)
@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    print(f"Получены данные: {data}")
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)