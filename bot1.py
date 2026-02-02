import telebot


TOKEN = "8504944286:AAGnv64gl5iDZzjHxoP2h8rWHj11HCe_OOA"


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id,  "Привет я базовый бот")

@bot.message_handler(func=lambda message:True)
def echo_all(message):
    bot.send_message(message.chat.id, f"Вы написали: {message.text}")


    print("Бот запущен...")
    bot.infinity_polling()