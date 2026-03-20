import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, InlineQueryHandler
from telegram import InlineQueryResultGame

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("BOT_TOKEN", "8755631861:AAHEqylg0Kfx_W8j9wOtv-7-Rd2-_ka2aMg")
GAME_SHORT_NAME = "NishonOyini"
GAME_URL = "https://cool-banoffee-67fdf4.netlify.app/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🎯 O'yinni boshlash!", callback_game=True)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_game(GAME_SHORT_NAME, reply_markup=reply_markup)

async def game_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🎯 O'yinni boshlash!", callback_game=True)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_game(GAME_SHORT_NAME, reply_markup=reply_markup)

async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    results = [InlineQueryResultGame(id="1", game_short_name=GAME_SHORT_NAME)]
    await update.inline_query.answer(results)

async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query.game_short_name == GAME_SHORT_NAME:
        await query.answer(url=GAME_URL)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("game", game_command))
    app.add_handler(InlineQueryHandler(inline_query))
    app.add_handler(CallbackQueryHandler(callback_handler))
    logger.info("Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
