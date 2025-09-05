from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Привет! Это мой Flask-бот!"

@app.route('/webhook', methods=['POST'])
def webhook():
    # Здесь будет обработка от Алисы
    return {"text": "OK"}, 200