import os
import threading

from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardRemove, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

app_web = Flask(__name__)

@app_web.get("/")
def home():
    return "GK9 bot is running."

def channel_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Join Our Telegram Channel", url="https://t.me/galaxy99_kh")]
    ])

async def show_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "WELCOME TO SYARIKAT MY\n\n"
        "⚡️ 4 JENAMA • 1 KELUARGA\n"
        "⚡️ BERSATU BERSAMA 4DGANG\n"
        "⚡️ 4 JENAMA • 1 DESTINASI\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "⭐️ Kenali Jenama Kami & Terokai Lebih Banyak Pilihan!\n"
        "⭐️ DI BAWAH NAUNGAN 4DGANG GROUP\n\n"
        "⬇️ KUNJUNGI TELEGRAM KAMI DI BAWAH ⬇️"
    )
    banner_url = (
        "https://raw.githubusercontent.com/johnwck2009-ui/Gk9/main/"
        "bd38d828-161f-4af0-8dbd-4a28337cdfc5.jpeg"
    )
    if update.message:
        # Clear the old persistent gameplay keyboard shown at the bottom of the chat.
        await update.message.reply_text("\u2063", reply_markup=ReplyKeyboardRemove())
        await update.message.reply_photo(
            photo=banner_url,
            caption=welcome_text,
            reply_markup=channel_keyboard(),
        )
    elif update.callback_query:
        # Clear any old persistent gameplay keyboard before showing the welcome card.
        await update.callback_query.message.reply_text("\u2063", reply_markup=ReplyKeyboardRemove())
        await update.callback_query.message.reply_photo(
            photo=banner_url,
            caption=welcome_text,
            reply_markup=channel_keyboard(),
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_welcome(update, context)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_welcome(update, context)

def run_bot():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing.")
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    port = int(os.getenv("PORT", "10000"))
    threading.Thread(
        target=lambda: app_web.run(host="0.0.0.0", port=port),
        daemon=True,
    ).start()
    run_bot()
