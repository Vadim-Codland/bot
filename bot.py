import telebot
import q
import ya
import os  
import random
API_TOKEN = q.API_TOKEN

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['mem'])
def send_mem(message):
    image = os.listdir("image")
    image = random.choice(image)
    with open(f'image/{image}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Привет, чем я могу помочь?")


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, ya.gpt(message.text))


bot.infinity_polling()
