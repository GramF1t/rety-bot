import telebot
from dotenv import load_dotenv
import os
import utils
load_dotenv()

my_tg_token = os.getenv("TOKEN")

bot = telebot.TeleBot(my_tg_token)
print('Бот запущено!')


@bot.message_handler(commands=["predict"])
def predict_message(message):
    result = utils.predict_future()
    bot.send_message(message.chat.id, f"я зараз вгадаю майбутнє {result}")


@bot.message_handler(commands=["wish"])
def wish_message(message):
    result = utils.generate_wish()
    bot.send_message(message.chat.id, f"зараз побажаю - {result}")


@bot.message_handler(commands=["paper_scissors_rock"])
def paper_scissors_rock_message(message):
    result = utils.paper_scissors_rock()
    bot.send_message(message.chat.id, f"захотів пограти я вибираю - {result}")


@bot.message_handler(commands=["password"])
def password_message(message):
    result = utils.generate_password()
    bot.send_message(message.chat.id, f"захотів пароль ось тобі - {result}")


@bot.message_handler(commands=["compliment"])
def compliment_message(message):
    result = utils.generate_compliment()
    bot.send_message(message.chat.id, f"ось тобі комплімент - {result}")


@bot.message_handler(commands=["dice"])
def dice_message(message):
    result = utils.roll_dice()
    bot.send_message(message.chat.id, f"Бот підкинув кубик.- {result}")


@bot.message_handler(commands=['start'])
def start_message(message):
    print(message.from_user.id)
    print(message.from_user.first_name)
    print(message.from_user.last_name)
    print(message.from_user.username)
    print(message.from_user.email)
    print(message.from_user.phone_number)
    print(message.from_user.language)
    print(message.from_user.location)
    print(message.from_user.bio)
    print(message.from_user.github)
    print(message.from_user.website)
    print(message.from_user.twitter)
    print(message.from_user.instagram)
    print(message.from_user.linkedin)
    print(message.from_user.facebook)
    print(message.from_user.tictok)
    print(message.from_user.telegram)
    print(message.from_user.github_link)


bot.infinity_polling()
