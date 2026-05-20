import telebot
from telebot import types

TOKEN = "8704712322:AAE1yhV9lpRhvinCrXTm_tThTLVAqaKhpDs"

bot = telebot.TeleBot(TOKEN)

# =========================
# SETTINGS
# =========================

GROUP_USERNAME = "@bt1earninglab_07"
ADMIN_ID = 7543086097

product_name = "🔥 Premium Product"
product_price = "100 Tk"
payment_number = "01918948533"
welcome_text = "✅ Welcome To BT-1 Store"

users = set()

# =========================
# FORCE JOIN CHECK
# =========================

def is_joined(user_id):
    try:
        member = bot.get_chat_member(GROUP_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False


# =========================
# START COMMAND
# =========================

@bot.message_handler(commands=['start'])
def start(message):

    user_id = message.from_user.id
    users.add(user_id)

    if is_joined(user_id):

        markup = types.InlineKeyboardMarkup()

        buy_btn = types.InlineKeyboardButton(
            "🛒 Buy Product",
            callback_data="buy"
        )

        markup.add(buy_btn)

        bot.send_message(
            message.chat.id,
            welcome_text,
            reply_markup=markup
        )

    else:

        markup = types.InlineKeyboardMarkup()

        join_btn = types.InlineKeyboardButton(
            "📢 Join Group",
            url=f"https://t.me/{GROUP_USERNAME.replace('@', '')}"
        )

        check_btn = types.InlineKeyboardButton(
            "✅ Check Again",
            callback_data="check"
        )

        markup.add(join_btn)
        markup.add(check_btn)

        bot.send_message(
            message.chat.id,
            "❌ আগে Group Join করুন",
            reply_markup=markup
        )


# =========================
# ADMIN PANEL
# =========================

@bot.message_handler(commands=['admin'])
def admin_panel(message):

    if message.from_user.id != ADMIN_ID:
        return

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.row("📦 Product", "💳 Payment")
    markup.row("📝 Welcome", "📢 Broadcast")
    markup.row("👥 Users")

    bot.send_message(
        message.chat.id,
        "⚙️ Admin Panel",
        reply_markup=markup
    )


# =========================
# VIEW PRODUCT
# =========================

@bot.message_handler(func=lambda m: m.text == "📦 Product")
def view_product(message):

    if message.from_user.id != ADMIN_ID:
        return

    text = f"""
📦 Product: {product_name}

💵 Price: {product_price}
"""

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.row("✏️ Change Product")
    markup.row("🔙 Back")

    bot.send_message(message.chat.id, text, reply_markup=markup)


# =========================
# CHANGE PRODUCT
# =========================

@bot.message_handler(func=lambda m: m.text == "✏️ Change Product")
def change_product(message):

    if message.from_user.id != ADMIN_ID:
        return

    msg = bot.send_message(
        message.chat.id,
        "নতুন Product Name এবং Price লিখুন\n\nExample:\nNetflix Premium - 199 Tk"
    )

    bot.register_next_step_handler(msg, save_product)


def save_product(message):

    global product_name, product_price

    text = message.text

    if "-" in text:

        data = text.split("-")

        product_name = data[0].strip()
        product_price = data[1].strip()

        bot.send_message(
            message.chat.id,
            "✅ Product Updated"
        )

    else:
        bot.send_message(
            message.chat.id,
            "❌ ভুল Format"
        )


# =========================
# PAYMENT
# =========================

@bot.message_handler(func=lambda m: m.text == "💳 Payment")
def payment(message):

    if message.from_user.id != ADMIN_ID:
        return

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.row("✏️ Change Payment")
    markup.row("🔙 Back")

    bot.send_message(
        message.chat.id,
        f"💳 Current Payment:\n{payment_number}",
        reply_markup=markup
    )