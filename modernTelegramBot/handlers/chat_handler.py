from telegram import Update
from telegram.ext import ContextTypes
from services.ai_service import ask_gemini

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await update.message.reply_text("🤔 Thinking...")  # yha await lgya h kyoki library me ye fxn async ha 
    
    bot_reply =  ask_gemini(user_message) # yha nhi lgya kyoki synchronous bnaya ha ye fxn servoces file me
    await update.message.reply_text(bot_reply)
