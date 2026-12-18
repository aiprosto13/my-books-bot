# -*- coding: utf-8 -*-
import telebot
from telebot import types

TOKEN = "9001973109:AAGYswE7ds7SsP4GLCPP94iFcITmuFaWT4Y"
OWNER_CONTACT = "aiprosto13@gmail.com"

# ---------- Платёжные ссылки (Продамус) ----------

GUIDE_LINKS = {
    "kurier":     "https://link.payform.ru/?paymentLinkId=5dcec7cf-857e-48bc-ab74-9d3fe1c31285",
    "taksist":    "https://link.payform.ru/?paymentLinkId=c3184a60-5073-4b3b-b42b-36e0042a7fdc",
    "arenda":     "https://link.payform.ru/?paymentLinkId=72706e19-54d9-4a15-a701-718dd19bc1c5",
    "agregatory": "https://link.payform.ru/?paymentLinkId=8105ddec-7c82-4593-ad61-84e8b68115cb",
    "komplekt":   "https://link.payform.ru/?paymentLinkId=27057fa8-65cd-40b1-8159-6ff5b90ebad6",
}

STORY_LINKS = {
    "rasskaz_posledniy_kurier":  "https://link.payform.ru/?paymentLinkId=307776c0-b51d-4d24-9a12-66d2483ee58c",
    "povest_posledniy_kurier":   "https://link.payform.ru/?paymentLinkId=b7b960d0-8d23-4193-8e02-5a341c7c2b16",
    "rasskaz_nocnoy_tarif":      "https://link.payform.ru/?paymentLinkId=9e3d5ca2-727b-4f95-8414-6946c96a5eae",
    "rasskaz_dom_bez_9_etazha":  "https://link.payform.ru/?paymentLinkId=dc934817-fe61-4fd1-99f8-c048d3ec2719",
    "rasskaz_posledniy_passazhir": "https://link.payform.ru/?paymentLinkId=23de10b5-24b7-4a7e-8d0e-30f42df6cf80",
    "rasskaz_tarif_subbota":     "https://link.payform.ru/?paymentLinkId=9c92a91d-af06-424e-8027-af70220d4417",
}

GUIDE_PRICES = {
    "kurier": "499 ₽", "taksist": "399 ₽",
    "arenda": "299 ₽", "agregatory": "299 ₽",
    "komplekt": "990 ₽",
}

STORY_PRICES = {
    "rasskaz_posledniy_kurier":  "149 ₽",
    "povest_posledniy_kurier":   "299 ₽",
    "rasskaz_nocnoy_tarif":      "149 ₽",
    "rasskaz_dom_bez_9_etazha":  "149 ₽",
    "rasskaz_posledniy_passazhir": "149 ₽",
    "rasskaz_tarif_subbota":     "149 ₽",
}

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

# ---------- Старт ----------

@bot.message_handler(commands=["start"])
def cmd_start(message):
    kb = types.InlineKeyboardMarkup()
    kb.row(
        types.InlineKeyboardButton("🇷🇺 Я в России", callback_data="ru"),
        types.InlineKeyboardButton("🌍 Я в другой стране", callback_data="not_ru"),
    )
    bot.send_message(
        message.chat.id,
        "👋 Привет!\n\n"
        "Этот бот создан для курьеров и таксистов, работающих <b>в России</b>.\n\n"
        "Здесь вы найдёте практичные гайды о работе в доставке и такси, "
        "а также рассказы и повесть, вдохновлённые этой работой.\n\n"
        "Вы сейчас находитесь в России?",
        reply_markup=kb,
    )

@bot.callback_query_handler(func=lambda c: c.data == "not_ru")
def not_ru(call):
    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        "Вы в другой стране — напишите мне на почту, "
        f"я подскажу, что подойдёт под ваше законодательство: {OWNER_CONTACT}",
        call.message.chat.id, call.message.message_id,
    )

@bot.callback_query_handler(func=lambda c: c.data == "ru")
def to_menu(call):
    bot.answer_callback_query(call.id)
    main_menu(call.message.chat.id)

# ---------- Главное меню ----------

def main_menu(chat_id):
    kb = types.InlineKeyboardMarkup()
    kb.row(types.InlineKeyboardButton("🚚 Гайды", callback_data="guides"))
    kb.row(types.InlineKeyboardButton("📖 Рассказы", callback_data="stories"))
    kb.row(types.InlineKeyboardButton("💰 Оплата и возврат", callback_data="pay_info"))
    bot.send_message(
        chat_id,
        "Главное меню. Выберите раздел 👇",
        reply_markup=kb,
    )

def back_button():
    kb = types.InlineKeyboardMarkup()
    kb.row(types.InlineKeyboardButton("⬅️ В меню", callback_data="menu"))
    return kb

@bot.callback_query_handler(func=lambda c: c.data == "menu")
def cb_menu(call):
    bot.answer_callback_query(call.id)
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass
    main_menu(call.message.chat.id)

# ---------- Гайды ----------

GUIDE_LABELS = {
    "kurier":     "Гайд для курьеров",
    "taksist":    "Гайд для таксистов",
    "arenda":     "Гайд «Аренда авто под работу»",
    "agregatory": "Гайд «Все агрегаторы»",
    "komplekt":   "Комплект всех гайдов",
}

@bot.callback_query_handler(func=lambda c: c.data == "guides")
def cb_guides(call):
    bot.answer_callback_query(call.id)
    kb = types.InlineKeyboardMarkup()
    for key, label in GUIDE_LABELS.items():
        kb.row(types.InlineKeyboardButton(
            f"🛒 {label} — {GUIDE_PRICES[key]}", url=GUIDE_LINKS[key]
        ))
    kb.row(types.InlineKeyboardButton("⬅️ В меню", callback_data="menu"))
    bot.send_message(
        call.message.chat.id,
        "🚚 <b>Гайды</b>\n\n"
        "Практичные инструкции от действующих курьеров и таксистов.\n\n"
        "💡 Выгоднее взять <b>комплект всех гайдов за 990 ₽</b> — "
        "вместо 1 499 ₽ по отдельности. Экономия 509 ₽.\n\n"
        "Нажмите на нужный гайд — оплата откроется на защищённой странице Продамус.",
        reply_markup=kb,
    )

# ---------- Рассказы ----------

STORY_LABELS = {
    "rasskaz_posledniy_kurier":  "Рассказ «Последний курьер»",
    "povest_posledniy_kurier":   "Повесть «Последний курьер»",
    "rasskaz_nocnoy_tarif":      "Рассказ «Ночной тариф»",
    "rasskaz_dom_bez_9_etazha":  "Рассказ «Дом без девятого этажа»",
    "rasskaz_posledniy_passazhir": "Рассказ «Последний пассажир»",
    "rasskaz_tarif_subbota":     "Рассказ «Тариф Суббота»",
}

@bot.callback_query_handler(func=lambda c: c.data == "stories")
def cb_stories(call):
    bot.answer_callback_query(call.id)
    kb = types.InlineKeyboardMarkup()
    for key, label in STORY_LABELS.items():
        kb.row(types.InlineKeyboardButton(
            f"📖 {label} — {STORY_PRICES[key]}", url=STORY_LINKS[key]
        ))
    kb.row(types.InlineKeyboardButton("⬅️ В меню", callback_data="menu"))
    bot.send_message(
        call.message.chat.id,
        "📖 <b>Рассказы</b>\n\n"
        "Художественная проза о жизни курьеров и таксистов — о ночных сменах, "
        "пассажирах и дорогах. Рассказы — 149 ₽, повесть — 299 ₽.\n\n"
        "Нажмите на название, чтобы купить и читать.",
        reply_markup=kb,
    )

# ---------- Оплата и возврат ----------

@bot.callback_query_handler(func=lambda c: c.data == "pay_info")
def cb_pay_info(call):
    bot.answer_callback_query(call.id)
    bot.send_message(
        call.message.chat.id,
        "💰 <b>Оплата</b>\n\n"
        "Оплата проходит на защищённой странице Продамус. После оплаты вы сразу "
        "получаете доступ к материалу — всё приходит автоматически.\n\n"
        "<b>Возврат</b>\n\n"
        "Все материалы — электронные товары. Доступ открывается мгновенно, "
        "поэтому возврат средств не производится. Покупая гайд или рассказ, вы "
        "получаете описание его содержания на странице оплаты — ознакомьтесь перед покупкой.\n\n"
        "Если возникла техническая проблема (файл не открылся, оплата прошла, "
        f"а доступа нет) — напишите мне на почту: {OWNER_CONTACT}. Решим лично.",
        reply_markup=back_button(),
    )

print("Бот запущен")
bot.infinity_polling()
