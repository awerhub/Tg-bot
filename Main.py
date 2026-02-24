import telebot
import os

TOKEN = os.getenv("7660869244:AAHEbtO0AXrAlJD85smlXGskC203pfuLqec")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Я работаю 24/7 ✅")

bot.infinity_polling()
