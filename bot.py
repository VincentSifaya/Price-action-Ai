
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Price Action AI 2027!\n\n"
        "Your educational trading assistant.\n\n"
        "Commands:\n"
        "/learn - Learn price action\n"
        "/market - View simulated market analysis\n"
        "/zones - Learn supply and demand\n"
        "/liquidity - Learn liquidity sweeps\n"
        "/candles - Learn candlestick patterns"
    )

async def learn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "PRICE ACTION LESSON\n\n"
        "Price action studies how price moves "
        "using candlesticks, trends and market structure."
    )

async def market(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SIMULATED MARKET ANALYSIS\n\n"
        "Higher timeframe: 1H\n"
        "Example trend: Uptrend\n"
        "Area of interest: Demand zone\n"
        "Confirmation: Await bullish confirmation\n\n"
        "Educational example only. Not a live signal."
    )

async def zones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SUPPLY AND DEMAND\n\n"
        "Supply: An area where selling pressure "
        "may increase.\n"
        "Demand: An area where buying pressure "
        "may increase."
    )

async def liquidity(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "LIQUIDITY EDUCATION\n\n"
        "A liquidity sweep occurs when price moves "
        "beyond a visible high or low and then "
        "returns inside the previous range."
    )

async def candles(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "CANDLESTICK EDUCATION\n\n"
        "Learn about:\n"
        "- Hammer\n"
        "- Engulfing candle\n"
        "- Doji\n"
        "- Pin bar"
    )

def main():
    if not TOKEN:
        raise RuntimeError("Telegram token is missing.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("learn", learn))
    app.add_handler(CommandHandler("market", market))
    app.add_handler(CommandHandler("zones", zones))
    app.add_handler(CommandHandler("liquidity", liquidity))
    app.add_handler(CommandHandler("candles", candles))

    print("Price Action AI 2027 is running.")
    app.run_polling()

if __name__ == "__main__":
    main()
