import os
import yfinance as yf
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("TOKEN")

def get_data():
    sp500 = yf.Ticker("^GSPC")
    vuaa = yf.Ticker("VUAA.MI")

    sp500_price = sp500.history(period="1d")["Close"].iloc[-1]
    vuaa_price = vuaa.history(period="1d")["Close"].iloc[-1]

    return sp500_price, vuaa_price

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot activo. Usa /precio /sp500 /vuaa")

async def precio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sp500, vuaa = get_data()
    await update.message.reply_text(
        f"📊 Mercado:\n\nS&P 500: {sp500:.2f}\nVUAA: {vuaa:.2f} €"
    )

async def sp500(update: Update, context: ContextTypes.DEFAULT_TYPE):
    sp500, _ = get_data()
    await update.message.reply_text(f"📈 S&P 500: {sp500:.2f}")

async def vuaa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    _, vuaa = get_data()
    await update.message.reply_text(f"💶 VUAA: {vuaa:.2f} €")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("precio", precio))
app.add_handler(CommandHandler("sp500", sp500))
app.add_handler(CommandHandler("vuaa", vuaa))

print("Bot corriendo en Render...")
app.run_polling()