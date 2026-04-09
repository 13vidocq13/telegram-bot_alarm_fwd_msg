import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# async def get_chatId(update: Update, context: ContextTypes.DEFAULT_TYPE): print(update.message.chat_id)
# async def get_chatId(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     chat = update.effective_chat
#     print("CHAT ID:", chat.id)



TOKEN = "8780610467:AAHE_jIqYMo8MY1rn4qtTWOfVphGCjDoTQo"
YOUR_ID = -5012564023
#  1565309513
CHANNEL_ID = -1003973801691

KEYWORDS = ["атака", "грааль", "озеро"]

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message or update.channel_post

    if msg and msg.text:
        text = msg.text.lower()

        print("ПРИШЛО:", text)

        if any(word in text for word in KEYWORDS):
            print("НАЙДЕНО!")

            await context.bot.forward_message(
                chat_id=CHANNEL_ID,
                from_chat_id=YOUR_ID,
                message_id=msg.message_id
            )

# async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     if update.message and update.message.text:
#         text = update.message.text.lower()

#         if any(word in text for word in KEYWORDS):
#             await context.bot.send_message(
#                 chat_id=YOUR_ID,
#                 text=f"⚠️ Найдено слово:\n\n{update.message.text}"
#             )

# async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     if update.message and update.message.text:
#         text = update.message.text.lower()

#         if any(re.search(rf"\b{word}\b", text) for word in KEYWORDS):
#             print("ПРИШЛО СООБЩЕНИЕ:", update.message.text)
#             await context.bot.forward_message(
#                 chat_id=CHANNEL_ID,
#                 from_chat_id=update.message.chat_id,
#                 message_id=update.message.message_id,
#             )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, handle_message))
# app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
# app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), get_chatId))

print("Бот запущен...")
app.run_polling()