from telegram import Update
from telegram.ext import ContextTypes

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    description = """
🤖 AI Bot powered by Gemini

✨ Features:
• Chat with AI
• Smart replies using Google's Gemini model
• /start - Welcome message
• /about - Bot info

🚀 More features coming soon!
"""
    await update.message.reply_text(description)
