

import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from database import create_database, get_all_genres, get_random_film, get_random_film_by_genre

TOKEN = "8718609584:AAG9tjndbay8CNFbyp-rin5MtwQApeSv7pI"

bot = telebot.TeleBot(TOKEN)

create_database()


def keyboard():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(KeyboardButton("comedy"), KeyboardButton("action"))
    markup.row(KeyboardButton("horror"), KeyboardButton("drama"))
    markup.row(KeyboardButton("sci-fi"), KeyboardButton("romance"))
    markup.row(KeyboardButton("random movie"), KeyboardButton("all genres"))
    return markup


def film_message(film):
    genre = film[0]
    title = film[1]
    year = film[2]
    rating = film[3]
    description = film[4]

    return (
        f"🎬 <b>{title}</b>\n\n"
        f"🎭 Genre: {genre}\n"
        f"📅 Year: {year}\n"
        f"⭐ Rating: {rating}/10\n"
        f"📝 Description: {description}"
    )


def send_film(chat_id, film):
    image = film[5]

    try:
        bot.send_photo(
            chat_id,
            image,
            caption=film_message(film),
            parse_mode="HTML",
            reply_markup=keyboard()
        )
    except:
        bot.send_message(
            chat_id,
            film_message(film),
            parse_mode="HTML",
            reply_markup=keyboard()
        )


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Hello! I am <b>Film Chatbot</b>.\n\n"
        "I can recommend movies by genre.\n"
        "Choose a genre using buttons below 👇",
        parse_mode="HTML",
        reply_markup=keyboard()
    )


@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "📌 <b>Commands:</b>\n\n"
        "/start - start the bot\n"
        "/help - show help\n\n"
        "You can choose a genre using buttons.",
        parse_mode="HTML",
        reply_markup=keyboard()
    )


@bot.message_handler(func=lambda message: True)
def answer(message):
    if message.text is None:
        bot.send_message(
            message.chat.id,
            "❌ Please send text or choose a button.",
            reply_markup=keyboard()
        )
        return

    text = message.text.lower()
    genres = get_all_genres()

    if text == "all genres":
        genres_text = "\n".join(genres)

        bot.send_message(
            message.chat.id,
            "🎭 Available genres:\n\n" + genres_text,
            reply_markup=keyboard()
        )

    elif text == "random movie":
        film = get_random_film()

        if film:
            send_film(message.chat.id, film)
        else:
            bot.send_message(
                message.chat.id,
                "No films found.",
                reply_markup=keyboard()
            )

    elif text in genres:
        film = get_random_film_by_genre(text)

        if film:
            send_film(message.chat.id, film)
        else:
            bot.send_message(
                message.chat.id,
                "No films found in this genre.",
                reply_markup=keyboard()
            )

    else:
        bot.send_message(
            message.chat.id,
            "❌ I do not know this genre.\n\n"
            "Please choose a genre using buttons below.",
            reply_markup=keyboard()
        )


print("Bot is running...")

try:
    bot.polling(non_stop=True)
except Exception as error:
    print("ERROR:", error)
    input("Press Enter to close...")
