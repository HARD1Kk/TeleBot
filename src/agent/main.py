import logging

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from agent.config.app_settings import settings

logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.info("Received /start command")

    # logger.info(f"📨 Message from chat_id={chat_id}: '{update.message.text}'")
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text="I'm a bot, please talk to me!"
    )


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Available commands:\n/start - Start the bot\n/help - Show this help message"
    )


def main():

    from agent.utils.logger import setup_logging

    setup_logging()
    token = settings.token

    application = ApplicationBuilder().token(token).build()

    start_handler = CommandHandler("start", start)
    help_handler = CommandHandler("help", help)

    application.add_handler(start_handler)
    application.add_handler(help_handler)

    application.run_polling()


if __name__ == "__main__":
    main()
