from telegram import Update
from telegram.ext import (Application, CommandHandler, ContextTypes, MessageHandler, filters)
from config import BOT_TOKEN
from ai import ask_ai
from database import create_tables, save_message, get_message



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я AI-ассистент. Напиши мне что-нибудь.")

async def handle_message(update:Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    user_id = update.effective_user.id 

    save_message(user_id, "user", user_message)

    await update.message.reply_text('Думаю ...')

    try:
        messages = get_message(user_id)

        answer = ask_ai(messages)

        save_message(user_id, "assistant", answer)
        await update.message.reply_text(answer)
    except Exception as e: 
        await update.message.reply_text(f'Ошибка:{e}')

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
create_tables()

app.run_polling()