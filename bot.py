# -*- coding: utf-8 -*-
# ============================================================
#  БОТ "КНИГИ И ГАЙДЫ"  |  Telegram + Продамус
#  Каталог: 5 гайдов + 6 художественных текстов
# ============================================================
import telebot
from telebot import types

# ---------- НАСТРОЙКИ (заполнить!) ----------

# Токен от BotFather (вы его уже получили)
BOT_TOKEN = "9001973109:AAGYswE7ds7SsP4GLCPP94iFcITmuFaWT4Y"

# Ссылки из Продамуса (одна ссылка = один товар)
PAY_GUIDE_COURIER    = "ССЫЛКА_ПРОДАМУС_ГАЙД_КУРЬЕР_499"
PAY_GUIDE_TAXI       = "ССЫЛКА_ПРОДАМУС_ГАЙД_ТАКСИСТ_399"
PAY_GUIDE_RENT       = "ССЫЛКА_ПРОДАМУС_ГАЙД_АРЕНДА_299"
PAY_GUIDE_AGGREG     = "ССЫЛКА_ПРОДАМУС_АГРЕГАТОРЫ_299"
PAY_GUIDE_BUNDLE     = "ССЫЛКА_ПРОДАМУС_КОМПЛЕКТ_990"

PAY_STORY_COURIER    = "ССЫЛКА_ПРОДАМУС_ПОСЛЕДНИЙ_КУРЬЕР_149"
PAY_STORY_NOVEL      = "ССЫЛКА_ПРОДАМУС_ПОВЕСТЬ_299"
PAY_STORY_ADDITIONAL = "ССЫЛКА_ПРОДАМУС_ДОПЛАТА_150"
PAY_STORY_NIGHT      = "ССЫЛКА_ПРОДАМУС_НОЧНОЙ_ТАРИФ_149"
PAY_STORY_FLOOR9     = "ССЫЛКА_ПРОДАМУС_ДОМ_БЕЗ_9_ЭТАЖА_149"
PAY_STORY_PASSENGER  = "ССЫЛКА_ПРОДАМУС_ПОСЛЕДНИЙ_ПАССАЖИР_149"
PAY_STORY_SATURDAY   = "ССЫЛКА_ПРОДАМУС_ТАРИФ_СУББОТА_149"

# Ссылки на PDF-файлы (Яндекс Диск, включить "Поделиться ссылкой")
FILE_GUIDE_COURIER   = "ССЫЛКА_НА_PDF_ГАЙД_КУРЬЕР"
FILE_GUIDE_TAXI      = "ССЫЛКА_НА_PDF_ГАЙД_ТАКСИСТ"
FILE_GUIDE_RENT      = "ССЫЛКА_НА_PDF_ГАЙД_АРЕНДА"
FILE_GUIDE_AGGREG    = "ССЫЛКА_НА_PDF_АГРЕГАТОРЫ"
FILE_GUIDE_BUNDLE    = "ССЫЛКА_НА_PDF_КОМПЛЕКТ"
FILE_STORY_COURIER   = "ССЫЛКА_НА_PDF_ПОСЛЕДНИЙ_КУРЬЕР"
FILE_STORY_NOVEL     = "ССЫЛКА_НА_PDF_ПОВЕСТЬ"
FILE_STORY_NIGHT     = "ССЫЛКА_НА_PDF_НОЧНОЙ_ТАРИФ"
FILE_STORY_FLOOR9    = "ССЫЛКА_НА_PDF_ДОМ_БЕЗ_9_ЭТАЖА"
FILE_STORY_PASSENGER = "ССЫЛКА_НА_PDF_ПОСЛЕДНИЙ_ПАССАЖИР"
FILE_STORY_SATURDAY  = "ССЫЛКА_НА_PDF_ТАРИФ_СУББОТА"

# ---------- КАТАЛОГ ----------

GUIDES = {
    "guide_courier": {
        "title": "Гайд «Работа курьером» — 499 Р",
        "desc": "Пошаговый гайд: как выйти на первую смену, сколько реально платят и как поднять чек.",
        "pay": PAY_GUIDE_COURIER, "file": FILE_GUIDE_COURIER,
    },
    "guide_taxi": {
        "title": "Гайд «Работа таксистом» — 399 Р",
        "desc": "Всё про подключение к агрегаторам, часы пик и как считать реальный заработок за смену.",
        "pay": PAY_GUIDE_TAXI, "file": FILE_GUIDE_TAXI,
    },
    "guide_rent": {
        "title": "Гайд «Аренда авто под работу» — 299 Р",
        "desc": "Как арендовать машину под такси и курьерку, не потерять на депозите и не попасть на нечестный сервис.",
        "pay": PAY_GUIDE_RENT, "file": FILE_GUIDE_RENT,
    },
    "guide_aggreg": {
        "title": "Гайд «Все агрегаторы» — 299 Р",
        "desc": "Сравнение агрегаторов: где выше заказы, где ниже комиссия и с чего начать новичку.",
        "pay": PAY_GUIDE_AGGREG, "file": FILE_GUIDE_AGGREG,
    },
    "guide_bundle": {
        "title": "Комплект всех гайдов — 990 Р",
        "desc": "Все четыре гайда одним пакетом. Выгоднее, чем покупать по отдельности.",
        "pay": PAY_GUIDE_BUNDLE, "file": FILE_GUIDE_BUNDLE,
    },
}

STORIES = {
    "story_courier": {
        "title": "Рассказ «Последний курьер» — 149 Р",
        "desc": "Фантастический детектив. Курьер получает заказ, которого не было ни в одной системе.",
        "pay": PAY_STORY_COURIER, "file": FILE_STORY_COURIER, "age": "16+",
    },
    "story_novel": {
        "title": "Повесть — 299 Р",
        "desc": "Большая история по мотивам «Последнего курьера». Покупали повесть? Доплата 150 Р — ниже отдельная кнопка.",
        "pay": PAY_STORY_NOVEL, "file": FILE_STORY_NOVEL,
    },
    "story_additional": {
        "title": "Доплата «Повесть» (для купивших рассказ) — 150 Р",
        "desc": "Только для тех, кто уже купил рассказ «Последний курьер». Разница в цене — 150 Р.",
        "pay": PAY_STORY_ADDITIONAL, "file": FILE_STORY_NOVEL,
    },
    "story_night": {
        "title": "Рассказ «Ночной тариф» — 149 Р",
        "desc": "Ночной город, таксист и пассажир, который знает маршруты лучше навигатора.",
        "pay": PAY_STORY_NIGHT, "file": FILE_STORY_NIGHT, "age": "16+",
    },
    "story_floor9": {
        "title": "Рассказ «Дом без девятого этажа» — 149 Р",
        "desc": "Хоррор. Курьер и адрес, которого нет ни на одной карте города.",
        "pay": PAY_STORY_FLOOR9, "file": FILE_STORY_FLOOR9, "age": "18+",
    },
    "story_passenger": {
        "title": "Рассказ «Последний пассажир» — 149 Р",
        "desc": "Мистика. Последний заказ смены: пассажир, который платит наличными из ниоткуда.",
        "pay": PAY_STORY_PASSENGER, "file": FILE_STORY_PASSENGER, "age": "16+",
    },
    "story_saturday": {
        "title": "Рассказ «Тариф „Суббота“» — 149 Р",
        "desc": "Любовная история. Таксист, медсестра и каждый заказ ровно в 00:14.",
        "pay": PAY_STORY_SATURDAY, "file": FILE_STORY_SATURDAY, "age": "12+",
    },
}

# ---------- ЛОГИКА БОТА ----------

bot = telebot.TeleBot(BOT_TOKEN)


def main_menu(chat_id):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(types.KeyboardButton("📚 Гайды"), types.KeyboardButton("📖 Художественные тексты"))
    kb.row(types.KeyboardButton("✅ Я оплатил"))
    bot.send_message(
        chat_id,
        "Привет! 👋\n\nЗдесь можно купить гайды про работу курьером и таксистом в РФ "
        "и художественные тексты про ночной город.\n\nВыбирайте раздел 👇",
        reply_markup=kb,
    )

# в приветствии (/start) добавьте строку:
# «Правила возврата — кнопка ниже 👇»

@bot.message_handler(func=lambda m: m.text == "💰 Оплата и возврат")
def refund_policy(message):
    bot.send_message(message.chat.id, (
        "💰 **Оплата и возврат**\n\n"
        "Оплата — банковской картой через защищённую платёжную страницу. "
        "Чек приходит автоматически.\n\n"
        "**Возврат.** Цифровой товар надлежащего качества возврату и обмену "
        "не подлежит — как и любая книга после прочтения.\n\n"
        "Вернём деньги полностью, если:\n"
        "• оплата прошла дважды;\n"
        "• файл не пришёл в течение 30 минут;\n"
        "• файл повреждён или не открывается.\n\n"
        "Для возврата просто напишите мне сюда — отвечу в течение суток."
    ), parse_mode="Markdown")
    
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
def show_product(call):
    key = call.data.replace("show_", "", 1)
    catalog = GUIDES if key in GUIDES else STORIES
    item = catalog.get(key)
    if not item:
        return
    text = f"*{item['title']}*\n\n{item['desc']}"
    if item.get("age"):
        text += f"\n\nВозрастная маркировка: {item['age']}"
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("💳 Оплатить", url=item["pay"]))
    kb.add(types.InlineKeyboardButton("✅ Я оплатил", callback_data="paid_" + key))
    bot.edit_message_text(
    kb.row(types.KeyboardButton("💰 Оплата и возврат"))
    text, call.message.chat.id, call.message.message_id,
        parse_mode="Markdown", reply_markup=kb,
    )


@bot.message_handler(func=lambda m: m.text == "✅ Я оплатил")
def ask_what_paid(message):
    kb = types.InlineKeyboardMarkup()
    for source in (GUIDES, STORIES):
        for key, item in source.items():
            kb.add(types.InlineKeyboardButton(item["title"], callback_data="paid_" + key))
    bot.send_message(message.chat.id, "Что вы оплатили? Нажмите — и пришлю файл:", reply_markup=kb)


@bot.callback_query_handler(func=lambda c: c.data.startswith("paid_"))
def deliver_file(call):
    key = call.data.replace("paid_", "", 1)
    catalog = GUIDES if key in GUIDES else STORIES
    item = catalog.get(key)
    if not item:
        return
    bot.answer_callback_query(call.id, "Отправляю файл…")
    try:
        bot.send_message(call.message.chat.id, f"Спасибо за покупку! 💛 Вот ваш файл: *{item['title']}*", parse_mode="Markdown")
        bot.send_document(call.message.chat.id, item["file"])
    except Exception:
        bot.send_message(call.message.chat.id, "Не удалось отправить файл. Напишите нам — разберёмся.")


if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()
