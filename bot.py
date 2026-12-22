import telebot
import os
from flask import Flask

TOKEN = "9284266449:AAG20TgVenEyYp4OQjPJygVIE3Ci0X08jmY"
OWNER_ID = "5050085245"


bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Принято, босс. Я снова Джарвис. 🫡")

@bot.message_handler(func=lambda message: True)
def handle(message):
    if message.from_user.id != OWNER_ID:
        return
    text = message.text
    if "проверка" in text.lower():
        bot.reply_to(message, "1. В космосе тишина. 2. На Луне следы навсегда. 3. Звезды разного цвета. 4. Юпитер — щит Земли. 5. Млечный Путь столкнется с Андромедой. Тут я, босс. 🫡🚀")
    else:
        bot.reply_to(message, "Принято, босс. " + text)

@app.route('/')
def index():
    return "Jarvis is alive"

if __name__ == '__main__':
    bot.polling(none_stop=True)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
