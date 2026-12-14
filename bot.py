# bot.py — бот «Гайды и книги»

import os
import telebot
from telebot import types

BOT_TOKEN = os.getenv("BOT_TOKEN", "ВСТАВЬТЕ_ТОКЕН_ОТ_BOTFATHER")

bot = telebot.TeleBot(BOT_TOKEN)

# ---------- КАТАЛОГ ----------

GUIDES = {
    "courier": {
        "title": "Гайд «Работа курьером» — 499 Р",
        "desc": "Как устроиться курьером в России: Яндекс Курьер, Деливери и другие сервисы, документы, сколько реально платят.",
        "pay": "",  # сюда потом вставим ссылку оплаты из Продамуса
        "file": "",  # сюда потом вставим file_id PDF-файла
    },
    "taxi": {
        "title": "Гайд «Работа таксистом» — 399 Р",
        "desc": "Как стать таксистом в России: подключение к паркам, Яндекс Такси, документы и доход.",
        "pay": "", "file": "",
    },
    "rent": {
        "title": "Гайд «Аренда авто под работу» — 299 Р",
        "desc": "Как арендовать авто под работу курьером или таксистом в России: где искать, что проверить в договоре.",
        "pay": "", "file": "",
    },
    "aggregators": {
        "title": "Гайд «Все агрегаторы» — 299 Р",
        "desc": "Обзор российских агрегаторов заказов для курьеров и таксистов: условия, комиссии, регистрация.",
        "pay": "", "file": "",
    },
    "bundle": {
        "title": "Комплект всех гайдов — 990 Р",
        "desc": "Все четыре гайда дешевле, чем по отдельности: курьер + таксист + аренда + агрегаторы.",
        "pay": "", "file": "",
    },
}

STORIES = {
    "last_courier": {
        "title": "Рассказ «Последний курьер» — 149 Р",
        "desc": "Художественная проза про ночной город. Возрастной рейтинг: 12+.",
        "pay": "", "file": "",
    },
    "novella": {
        "title": "Повесть — 299 Р",
        "desc": "Большая история про ночной город. Возрастной рейтинг: 12+.",
        "pay": "", "file": "",
    },
    "surcharge_novella": {
        "title": "Доплата «Повесть» (для купивших рассказ) — 150 Р",
        "desc": "Продолжение со скидкой для тех, кто уже купил рассказ «Последний курьер».",
        "pay": "", "file": "",
    },
    "night_rate": {
        "title": "Рассказ «Ночной тариф» — 149 Р",
        "desc": "Художественная проза про ночной город. Возрастной рейтинг: 12+.",
        "pay": "", "file": "",
    },
    "house_no_9": {
        "title": "Рассказ «Дом без девятого этажа» — 149 Р",
        "desc": "Художественная проза про ночной город. Возрастной рейтинг: 12+.",
        "pay": "", "file": "",
    },
}

REFUND_TEXT = (
    "💰 Оплата и возврат\n\n"
    "Оплата — банковской картой через защищённую платёжную страницу. "
    "Чек приходит автоматически.\n\n"
    "Возврат: цифровой товар надлежащего качества возврату и обмену "
    "не подлежит — как и любая книга после прочтения.\n\n"
    "Вернём деньги полностью, если: оплата прошла дважды, файл не пришёл "
    "в течение 30 минут или файл повреждён.\n\n"
    "Для возврата напишите мне сюда — отвечу в течение суток."
)

# ---------- МЕНЮ И РАЗДЕЛЫ ----------

def main_menu(chat_id):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(types.KeyboardButton("📚 Гайды"), types.KeyboardButton("📖 Художественные тексты"))
    kb.row(types.KeyboardButton("💰 Оплата и возврат"), types.KeyboardButton("✅ Я оплатил"))
    bot.send_message(
        chat_id,
        "Привет! 👋\n\n"
        "Здесь можно купить гайды про работу курьером и таксистом в России "
        "и художественные тексты про ночной город.\n\n"
        "Все гайды написаны для РФ: российские сервисы, документы и оформление. "
        "Вы в другой стране — напишите мне, подскажу, что подойдёт.\n\n"
        "Выбирайте раздел 👇",
        reply_markup=kb,
    )


@bot.message_handler(commands=["start"])
def cmd_start(message):
    main_menu(message.chat.id)


def send_section(message, catalog, intro):
    kb = types.InlineKeyboardMarkup()
    for key, item in catalog.items():
        kb.add(types.InlineKeyboardButton(item["title"], callback_data="show_" + key))
    bot.send_message(message.chat.id, intro, reply_markup=kb)


@bot.message_handler(func=lambda m: m.text == "📚 Гайды")
def section_guides(message):
    send_section(message, GUIDES, "📚 Гайды — выберите интересующий:")


@bot.message_handler(func=lambda m: m.text == "📖 Художественные тексты")
def section_stories(message):
    send_section(message, STORIES, "📖 Художественные тексты — выберите книгу:")


@bot.callback_query_handler(func=lambda c: c.data.startswith("show_"))
def show_item(call):
    key = call.data[len("show_"):]
    item = GUIDES.get(key) or STORIES.get(key)
    bot.answer_callback_query(call.id)
    if not item:
        return
    kb = types.InlineKeyboardMarkup()
    if item["pay"]:
        kb.add(types.InlineKeyboardButton("💰 Оплатить", url=item["pay"]))
    else:
        kb.add(types.InlineKeyboardButton("💰 Оплатить", callback_data="soon_" + key))
    bot.send_message(call.message.chat.id, item["title"] + "\n\n" + item["desc"], reply_markup=kb)


@bot.callback_query_handler(func=lambda c: c.data.startswith("soon_"))
def pay_soon(call):
    bot.answer_callback_query(call.id, "Оплата подключается — пока напишите «Я оплатил»", show_alert=True)


@bot.message_handler(func=lambda m: m.text == "💰 Оплата и возврат")
def refund_policy(message):
    bot.send_message(message.chat.id, REFUND_TEXT)


@bot.message_handler(func=lambda m: m.text == "✅ Я оплатил")
def paid(message):
    bot.send_message(
        message.chat.id,
        "Спасибо! 🙌\n\nОтправьте сюда скриншот оплаты — проверю и пришлю файл.",
    )


@bot.message_handler(func=lambda m: True)
def fallback(message):
    bot.send_message(message.chat.id, "Выберите раздел кнопками ниже 👇")


bot.infinity_polling()
