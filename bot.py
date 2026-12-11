
import os
import telebot

TOKEN = os.environ["BOT_TOKEN"]
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(
        message,
        "یادت باشه امیر پارسا کیری قویه، چیز نه؛ به طرز چشمگیری قویه! 😂"
    )

bot.infinity_polling()
