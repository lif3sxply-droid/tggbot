from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
import os

TOKEN = os.getenv("8113747075:AAHDbOrZ5VLku6XNfvxOzIjjOrUnOpD43iY")
GROUP_ID = int(os.getenv("GROUP_ID"))

async def forward(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type == "private" and update.message:
        await context.bot.send_message(
            chat_id=GROUP_ID,
            text=update.message.text
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, forward)
)

app.run_polling()
