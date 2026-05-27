import os
from flask import Flask, send_from_directory
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

app = Flask(__name__)

# Serve the game file from the 'public' folder
@app.route('/')
def game():
    return send_from_directory('public', 'index.html')

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # This triggers the game interface
    await update.message.reply_game(game_short_name="football_game")

if __name__ == '__main__':
    # Use environment variable for security
    TOKEN = os.environ.get("TOKEN")
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler("play", play))
    
    # Run the bot
    application.run_polling()