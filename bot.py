# -*- coding: utf-8 -*-
"""
Магазин гайдов и рассказов — нативная оплата через ЮKassa в Telegram.
Библиотека: pyTelegramBotAPI (pip install pyTelegramBotAPI)

ЧТО ЗАПОЛНИТЬ:
1. TOKEN          — токен бота от @BotFather (новый! старый отозвать через /revoke)
2. PROVIDER_TOKEN — платёжный токен ЮKassa из BotFather -> /mybots -> Payments
                    тестовый вида ...:TEST:... (потом замените на ...:LIVE:...)
3. file_id в CATALOG — паспорта файлов со склада (бот сам подскажет, см. ниже)
"""

import telebot
print("Бот запущен")
from telebot import types

TOKEN = "9001973109:AAHCg4kLJAjnHrIrTUS_LCPCbIqVDtM8i9M"
PROVIDER_TOKEN = "381764678:TEST:1576566"
OWNER_CONTACT = "aiprosto13@gmail.com"

# ---------- Каталог ----------
# file_id: пока пустые строки — после пересылки PDF боту он ответит file_id,
# скопируйте его сюда вместо ПУСТО.
# Для "komplekt" файл не нужен: бот выдаст все 4 гайда сам.

CATALOG = {
    # ---- Гайды ----
    "kurier": {
        "title": "Гайд для курьеров",
        "price": 49900,          # в копейках: 49900 = 499 руб.
        "file_id": "BQACAgIAAxkBAANnay9vLRsPYz5iX7FBBZD7KkDMJS8AAvy5AAKSHnlJWFFX58jjkW89BA",
        "type": "guide",
    },
    "taksist": {
        "title": "Гайд для таксистов",
        "price": 39900,
        "file_id": "BQACAgIAAxkBAANpay9wkV0i9mKmtorClj38zxw71fUAAv25AAKSHnlJcILnA-XYlVE9BA",
        "type": "guide",
    },
    "arenda": {
        "title": "Гайд «Аренда авто под работу»",
        "price": 29900,
        "file_id": "BQACAgIAAxkBAANray9w8E3Yh7s5fbtmpt79U5ZcJ_sAAv-5AAKSHnlJ7oNZllmDVG89BA",
        "type": "guide",
    },
    "agregatory": {
        "title": "Гайд «Все агрегаторы»",
        "price": 29900,
        "file_id": "BQACAgIAAxkBAANtay9xNXGr1MP5RCIDhE_j_J_omtAAAv65AAKSHnlJkb8kISdzMdA9BA",
        "type": "guide",
    },
    "komplekt": {
        "title": "Комплект всех гайдов",
        "price": 99000,
        "file_id": "",           # не заполняется — собирается из 4 гайдов
        "type": "bundle",
        "includes": ["kurier", "taksist", "arenda", "agregatory"],
    },
    # ---- Рассказы и повесть ----
    "rasskaz_posledniy_kurier": {
        "title": "Рассказ «Последний курьер»",
        "price": 14900,
        "file_id": "BQACAgIAAxkBAANvay9xsCvKHjYqWbojAAEODQrE6M0bAAIEugACkh55Sda6TPtnNcurPQQ",
        "type": "story",
    },
    "povest_posledniy_kurier": {
        "title": "Повесть «Последний курьер»",
        "price": 29900,
        "file_id": "BQACAgIAAxkBAANxay9x2Y5vO52uH9e6kHMOgX28hrgAAgO6AAKSHnlJMhpCimf8MEk9BA",
        "type": "story",
    },
    "rasskaz_nocnoy_tarif": {
        "title": "Рассказ «Ночной тариф»",
        "price": 14900,
        "file_id": "BQACAgIAAxkBAANzay9yCfZDv--O_weVEaKWKac7a8UAAga6AAKSHnlJA9OciwZxHLA9BA",
        "type": "story",
    },
    "rasskaz_dom_bez_9_etazha": {
        "title": "Рассказ «Дом без девятого этажа»",
        "price": 14900,
        "file_id": "BQACAgIAAxkBAAN1ay9yNRSaiUFDlep2tHSkW2uxzO4AAgW6AAKSHnlJ25N2YNg-4hs9BA",
        "type": "story",
    },
    "rasskaz_posledniy_passazhir": {
        "title": "Рассказ «Последний пассажир»",
        "price": 14900,
        "file_id": "BQACAgIAAxkBAAN3ay9yXHRCTnNSwqVXxDGCuy27iR4AAge6AAKSHnlJiw-yDVna7l09BA",
        "type": "story",
    },
    "rasskaz_tarif_subbota": {
        "title": "Рассказ «Тариф Суббота»",
        "price": 14900,
        "file_id": "BQACAgIAAxkBAAN5ay9ygo0sZ2jgNkryW8Gidxo_1tIAAgi6AAKSHnlJ8BxoaHE0erY9BA",
        "type": "story",
    },
}

def rub(kopeks):
    return f"{kopeks // 100} ₽"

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
    bot.send_message(chat_id, "Главное меню. Выберите раздел 👇", reply_markup=kb)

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

@bot.callback_query_handler(func=lambda c: c.data == "guides")
def cb_guides(call):
    bot.answer_callback_query(call.id)
    kb = types.InlineKeyboardMarkup()
    for key in ("kurier", "taksist", "arenda", "agregatory", "komplekt"):
        item = CATALOG[key]
        kb.row(types.InlineKeyboardButton(
            f"🛒 {item['title']} — {rub(item['price'])}",
            callback_data=f"buy:{key}",
        ))
    kb.row(types.InlineKeyboardButton("⬅️ В меню", callback_data="menu"))
    bot.send_message(
        call.message.chat.id,
        "🚚 <b>Гайды</b>\n\n"
        "Практичные инструкции от действующих курьеров и таксистов.\n\n"
        "💡 Выгоднее взять <b>комплект всех гайдов за 990 ₽</b> — "
        "вместо 1 499 ₽ по отдельности. Экономия 509 ₽.\n\n"
        "Нажмите на нужный гайд — откроется окно оплаты прямо в Telegram.",
        reply_markup=kb,
    )

# ---------- Рассказы ----------

@bot.callback_query_handler(func=lambda c: c.data == "stories")
def cb_stories(call):
    bot.answer_callback_query(call.id)
    kb = types.InlineKeyboardMarkup()
    for key in ("rasskaz_posledniy_kurier", "povest_posledniy_kurier",
                "rasskaz_nocnoy_tarif", "rasskaz_dom_bez_9_etazha",
                "rasskaz_posledniy_passazhir", "rasskaz_tarif_subbota"):
        item = CATALOG[key]
        kb.row(types.InlineKeyboardButton(
            f"📖 {item['title']} — {rub(item['price'])}",
            callback_data=f"buy:{key}",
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

# ---------- Счёт на оплату ----------

@bot.callback_query_handler(func=lambda c: c.data.startswith("buy:"))
def cb_buy(call):
    bot.answer_callback_query(call.id)
    key = call.data.split(":", 1)[1]
    item = CATALOG.get(key)
    if not item:
        return
    bot.send_invoice(
        call.message.chat.id,
        title=item["title"],
        description=item["title"] + ". Файл PDF придёт сразу после оплаты.",
        invoice_payload=key,                 # метка товара: бот по ней выдаст файл
        provider_token=PROVIDER_TOKEN,
        currency="RUB",
        prices=[types.LabeledPrice(label=item["title"], amount=item["price"])],
    )

# ---------- Проверка перед списанием (обязательный шаг) ----------

@bot.pre_checkout_query_handler(func=lambda q: True)
def pre_checkout(query):
    print(">>> Пришёл pre_checkout")
    # можно добавить доп. проверки; пока просто подтверждаем
    bot.answer_pre_checkout_query(query.id, ok=True)
    print(">>> Проверка пройдена, платёж одобрен")


# ---------- Успешная оплата: выдача файла ----------

def deliver_files(chat_id, key):
    item = CATALOG[key]
    if item["type"] == "bundle":
        file_ids = [CATALOG[k]["file_id"] for k in item["includes"]]
    else:
        file_ids = [item["file_id"]]

    missing = [i for i, fid in enumerate(file_ids) if not fid]
    if missing:
        bot.send_message(
            chat_id,
            "Оплата прошла, но файл ещё настраивается. Извините за задержку!\n"
            f"Напишите мне на почту — вышлю файл лично: {OWNER_CONTACT}",
        )
        return

    for fid in file_ids:
        bot.send_document(chat_id, fid)

    bot.send_message(
        chat_id,
        "✅ Спасибо за покупку!\n\n"
        "Выше — ваш файл (или файлы). Если что-то не открылось — "
        f"напишите мне: {OWNER_CONTACT}",
    )

@bot.message_handler(content_types=["successful_payment"])
def on_paid(message):
  print(">>> Оплата прошла:", message.successful_payment.invoice_payload)
  key = message.successful_payment.invoice_payload
  deliver_files(message.chat.id, key)

# ---------- Помощник: пересылка PDF боту -> file_id ----------
# Перешлите боту файл со склада — он ответит file_id.
# Не работает на пересланных из канала, где бот админ? Работает: главное,
# чтобы файл был документом (PDF).

@bot.message_handler(content_types=["document"])
def on_document(message):
    if getattr(message, "forward_from_chat", None) is not None or message.forward_date:
        fid = message.document.file_id
        name = message.document.file_name or "файл"
        bot.reply_to(
            message,
            f"Файл: {name}\nfile_id:\n{fid}\n\n"
            "Скопируйте строку file_id в CATALOG напротив нужного товара.",
        )
    else:
        bot.reply_to(
            message,
            "Это ваш файл — я работаю с пересланными из канала-склада.\n"
            "Перешлите мне PDF из канала, и я пришлю его file_id.",
        )

# ---------- Оплата и возврат ----------

@bot.callback_query_handler(func=lambda c: c.data == "pay_info")
def cb_pay_info(call):
    bot.answer_callback_query(call.id)
    bot.send_message(
        call.message.chat.id,
        "💰 <b>Оплата</b>\n\n"
        "Оплата проходит через ЮKassa прямо в Telegram — картой, SberPay, "
        "T-Pay или СБП. После оплаты файл приходит автоматически.\n\n"
        "<b>Возврат</b>\n\n"
        "Все материалы — электронные товары. Доступ открывается мгновенно, "
        "поэтому возврат средств не производится. Покупая гайд или рассказ, вы "
        "получаете описание его содержания в описании товара — ознакомьтесь "
        "перед покупкой.\n\n"
        "Если возникла техническая проблема (файл не открылся, оплата прошла, "
        f"а доступа нет) — напишите мне на почту: {OWNER_CONTACT}. Решим лично.",
        reply_markup=back_button(),
    )

if __name__ == "__main__":
    print("Бот запущен")
    bot.infinity_polling()
