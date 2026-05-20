@bot.message_handler(func=lambda m: m.text == "✏️ Change Payment")
def change_payment(message):

    if message.from_user.id != ADMIN_ID:
        return

    msg = bot.send_message(
        message.chat.id,
        "নতুন Payment Number পাঠান"
    )

    bot.register_next_step_handler(msg, save_payment)


def save_payment(message):

    global payment_number

    payment_number = message.text

    bot.send_message(
        message.chat.id,
        "✅ Payment Number Updated"
    )


# =========================
# WELCOME MESSAGE
# =========================

@bot.message_handler(func=lambda m: m.text == "📝 Welcome")
def welcome(message):

    if message.from_user.id != ADMIN_ID:
        return

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.row("✏️ Change Welcome")
    markup.row("🔙 Back")

    bot.send_message(
        message.chat.id,
        f"Current Welcome Message:\n\n{welcome_text}",
        reply_markup=markup
    )


@bot.message_handler(func=lambda m: m.text == "✏️ Change Welcome")
def change_welcome(message):

    if message.from_user.id != ADMIN_ID:
        return

    msg = bot.send_message(
        message.chat.id,
        "নতুন Welcome Message পাঠান"
    )

    bot.register_next_step_handler(msg, save_welcome)


def save_welcome(message):

    global welcome_text

    welcome_text = message.text

    bot.send_message(
        message.chat.id,
        "✅ Welcome Message Updated"
    )


# =========================
# USER COUNT
# =========================

@bot.message_handler(func=lambda m: m.text == "👥 Users")
def total_users(message):

    if message.from_user.id != ADMIN_ID:
        return

    bot.send_message(
        message.chat.id,
        f"👥 Total Users: {len(users)}"
    )


# =========================
# BROADCAST
# =========================

@bot.message_handler(func=lambda m: m.text == "📢 Broadcast")
def ask_broadcast(message):

    if message.from_user.id != ADMIN_ID:
        return

    msg = bot.send_message(
        message.chat.id,
        "✍️ Broadcast Message পাঠান"
    )

    bot.register_next_step_handler(msg, send_broadcast)


def send_broadcast(message):

    success = 0

    for user in users:
        try:
            bot.send_message(user, message.text)
            success += 1
        except:
            pass

    bot.send_message(
        message.chat.id,
        f"✅ Broadcast Sent To {success} Users"
    )


# =========================
# BACK BUTTON
# =========================

@bot.message_handler(func=lambda m: m.text == "🔙 Back")
def back(message):

    admin_panel(message)


# =========================
# CALLBACK BUTTONS
# =========================

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    user_id = call.from_user.id

    # BUY
    if call.data == "buy":

        if is_joined(user_id):

            text = f"""
📦 Product: {product_name}

💵 Price: {product_price}

💳 Payment Number:
{payment_number}
"""

            bot.send_message(
                call.message.chat.id,
                text
            )

        else:

            bot.answer_callback_query(
                call.id,
                "আগে Group Join করুন"
            )

    # CHECK JOIN
    elif call.data == "check":

        if is_joined(user_id):

            markup = types.InlineKeyboardMarkup()

            buy_btn = types.InlineKeyboardButton(
                "🛒 Buy Product",
                callback_data="buy"
            )

            markup.add(buy_btn)

            bot.edit_message_text(
                welcome_text,
                call.message.chat.id,
                call.message.message_id,
                reply_markup=markup
            )

        else:

            bot.answer_callback_query(
                call.id,
                "❌ এখনও Group Join করেননি"
            )


# =========================
# RUN BOT
# =========================

print("✅ Bot Running...")
bot.infinity_polling()