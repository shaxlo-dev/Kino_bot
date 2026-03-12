import os
import telebot
from telebot import types
from flask import Flask
from threading import Thread

# Render uchun veb-server
app = Flask('')
@app.route('/')
def home(): return "Kino Bot ishlayapti!"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# Bot qismi
TOKEN = "8741173619:AAEYghjFEBNDVPnVxV1GVgy3PEB3_CioeEQ" # @BotFather'dan olgan yangi tokeningiz
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🎬 **Kino Botga xush kelibsiz!**\n\nKino kodini yuboring (masalan: 101):", parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text.isdigit())
def search_movie(message):
    kod = message.text
    if kod == "101":
        bot.send_message(message.chat.id, "🎥 'O'rgimchak odam' kinosi topildi!")
    else:
        bot.send_message(message.chat.id, "😔 Bunday kodli kino topilmadi.")

if __name__ == "__main__":
    t = Thread(target=run)
    t.start()
    bot.infinity_polling()
