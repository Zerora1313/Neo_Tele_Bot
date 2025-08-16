from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from utils.config import TELEGRAM_BOT_TOKEN
from handlers.start_handler import start
from handlers.about_handler import about
from handlers.chat_handler import handle_message


def main():
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("❌ BOT_TOKEN not found in .env file")

    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    # Handles
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
