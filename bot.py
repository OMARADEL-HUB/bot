import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("8750538202:AAE2s7WbP5P6sMDQ7AETZ8ix_Pjw-OQ4CNw")
MY_CHAT_ID = int(os.environ.get("702156150"))

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.forward_message(
        chat_id=MY_CHAT_ID,
        from_chat_id=update.effective_chat.id,
        message_id=update.message.message_id
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, forward_message))

app.run_polling()
