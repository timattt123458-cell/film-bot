


import telebot
import random
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8718609584:AAG9tjndbay8CNFbyp-rin5MtwQApeSv7pI"

bot = telebot.TeleBot(TOKEN)

films = {
    "comedy": [
        {"title": "Home Alone", "year": 1990, "rating": 7.7, "desc": "Funny family Christmas movie."},
        {"title": "The Hangover", "year": 2009, "rating": 7.7, "desc": "Comedy about crazy friends in Las Vegas."},
        {"title": "The Mask", "year": 1994, "rating": 6.9, "desc": "A man finds a magical mask."},
        {"title": "Superbad", "year": 2007, "rating": 7.6, "desc": "Teen comedy about friendship."}
    ],
    "action": [
        {"title": "John Wick", "year": 2014, "rating": 7.4, "desc": "Stylish action movie about revenge."},
        {"title": "The Dark Knight", "year": 2008, "rating": 9.0, "desc": "Batman faces the Joker."},
        {"title": "Mad Max: Fury Road", "year": 2015, "rating": 8.1, "desc": "Fast desert action movie."},
        {"title": "Gladiator", "year": 2000, "rating": 8.5, "desc": "A Roman general seeks revenge."}
    ],
    "horror": [
        {"title": "The Conjuring", "year": 2013, "rating": 7.5, "desc": "Paranormal horror based on true events."},
        {"title": "It", "year": 2017, "rating": 7.3, "desc": "A scary clown terrorizes children."},
        {"title": "Insidious", "year": 2010, "rating": 6.8, "desc": "A family faces supernatural events."},
        {"title": "A Quiet Place", "year": 2018, "rating": 7.5, "desc": "People survive in silence from monsters."}
    ],
    "drama": [
        {"title": "Joker", "year": 2019, "rating": 8.4, "desc": "Psychological drama about Arthur Fleck."},
        {"title": "Forrest Gump", "year": 1994, "rating": 8.8, "desc": "Life story of a kind and simple man."},
        {"title": "The Green Mile", "year": 1999, "rating": 8.6, "desc": "Emotional prison drama."},
        {"title": "Fight Club", "year": 1999, "rating": 8.8, "desc": "Dark drama about identity and society."}
    ],
    "sci-fi": [
        {"title": "Interstellar", "year": 2014, "rating": 8.7, "desc": "Space journey to save humanity."},
        {"title": "Inception", "year": 2010, "rating": 8.8, "desc": "Dreams inside dreams."},
        {"title": "The Matrix", "year": 1999, "rating": 8.7, "desc": "Reality is not what it seems."},
        {"title": "Avatar", "year": 2009, "rating": 7.9, "desc": "Adventure on planet Pandora."}
    ],
    "romance": [
        {"title": "Titanic", "year": 1997, "rating": 7.9, "desc": "Romantic tragedy on the Titanic."},
        {"title": "La La Land", "year": 2016, "rating": 8.0, "desc": "Love story with music and dreams."},
        {"title": "The Notebook", "year": 2004, "rating": 7.8, "desc": "Classic romantic drama."},
        {"title": "Me Before You", "year": 2016, "rating": 7.4, "desc": "Touching romantic story."}
    ]
}

def keyboard():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(KeyboardButton("comedy"), KeyboardButton("action"))
    markup.row(KeyboardButton("horror"), KeyboardButton("drama"))
    markup.row(KeyboardButton("sci-fi"), KeyboardButton("romance"))
    markup.row(KeyboardButton("random movie"), KeyboardButton("all genres"))
    return markup

def film_message(film, genre):
    return (
        f"🎬 <b>{film['title']}</b>\n\n"
        f"🎭 Genre: {genre}\n"
        f"📅 Year: {film['year']}\n"
        f"⭐ Rating: {film['rating']}/10\n"
        f"📝 Description: {film['desc']}"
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
    text = message.text.lower()

    if text == "all genres":
        bot.send_message(
            message.chat.id,
            "🎭 Available genres:\n\n"
            "comedy\n"
            "action\n"
            "horror\n"
            "drama\n"
            "sci-fi\n"
            "romance",
            reply_markup=keyboard()
        )

    elif text == "random movie":
        genre = random.choice(list(films.keys()))
        film = random.choice(films[genre])
        bot.send_message(
            message.chat.id,
            film_message(film, genre),
            parse_mode="HTML",
            reply_markup=keyboard()
        )

    elif text in films:
        film = random.choice(films[text])
        bot.send_message(
            message.chat.id,
            film_message(film, text),
            parse_mode="HTML",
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
bot.polling()