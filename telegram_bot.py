from telegram.ext import Updater, CommandHandler
import config

STATE = {
    "running": False,
    "tp": config.DEFAULT_TP,
    "leverage": config.DEFAULT_LEVERAGE,
    "auto": True,
    "pair": None
}

def start(update, ctx):
    STATE["running"] = True
    update.message.reply_text("✅ Bot started")

def stop(update, ctx):
    STATE["running"] = False
    update.message.reply_text("⛔ Bot stopped")

def tp(update, ctx):
    STATE["tp"] = float(ctx.args[0])
    update.message.reply_text(f"TP set ${STATE['tp']}")

def leverage(update, ctx):
    STATE["leverage"] = int(ctx.args[0])
    update.message.reply_text(f"Leverage {STATE['leverage']}x")

def pair(update, ctx):
    STATE["pair"] = ctx.args[0].upper()
    STATE["auto"] = False
    update.message.reply_text(f"Pair set {STATE['pair']}")

def auto(update, ctx):
    STATE["auto"] = ctx.args[0].lower()=="on"
    update.message.reply_text(f"Auto scan {STATE['auto']}")

def status(update, ctx):
    update.message.reply_text(str(STATE))

def run():
    up = Updater(config.TELEGRAM_TOKEN, use_context=True)
    dp = up.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("stop", stop))
    dp.add_handler(CommandHandler("tp", tp))
    dp.add_handler(CommandHandler("leverage", leverage))
    dp.add_handler(CommandHandler("pair", pair))
    dp.add_handler(CommandHandler("auto", auto))
    dp.add_handler(CommandHandler("status", status))

    up.start_polling()
