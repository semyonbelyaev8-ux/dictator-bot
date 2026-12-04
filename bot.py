import telebot
from telebot.types import LabeledPrice

BOT_TOKEN = "9118837226:AAGIjQsEXn3P6dnhAKb2rLO_jogHyhamOSc"
NOTION_LINK = "https://coal-atlasaurus-393.notion.site/1-Dictator-OS-5-Plug-and-Play-AI-Workflows-42b8b0e0cd2c80ffbb61c92b84e2c799?pvs=143"
PRICE_STARS = 500

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
    text = (
        "⚡ **Dictator OS: 5 Plug-and-Play AI Workflows for macOS**\n\n"
        "Turn Telegram's Dictator from a basic voice-to-text tool into your personal Chief of Staff:\n\n"
        "• **Voice-to-Content:** Raw voice → ready X threads & LinkedIn posts\n"
        "• **Voice-to-Action:** Messy notes → prioritized tasks & deadlines\n"
        "• **Executive Reply:** Rough intent → crisp business emails & DMs\n"
        "• **Deep Distiller:** Long docs → 30-second executive brief & risk check\n"
        "• **Meta-Prompt Architect:** Build custom agent skills on the fly\n\n"
        "Tap the button below to unlock instant access (2-minute copy-paste setup):"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

    bot.send_invoice(
        chat_id=message.chat.id,
        title="Dictator OS (5 AI Workflows)",
        description="Full access to the Notion setup guide and 5 copy-paste system prompts for Telegram Dictator.",
        invoice_payload="dictator_os_pack_v1",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label="Dictator OS Access", amount=PRICE_STARS)],
    )


@bot.pre_checkout_query_handler(func=lambda query: True)
def checkout(pre_checkout_query):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)


@bot.message_handler(content_types=["successful_payment"])
def got_payment(message):
    success_text = (
        "✅ **Payment received! Welcome to Dictator OS.**\n\n"
        "Here is your private link to the setup guide and all 5 plug-and-play system instructions:\n\n"
        f"👉 {NOTION_LINK}\n\n"
        "Bookmark this page. Setup takes less than 2 minutes!"
    )
    bot.send_message(message.chat.id, success_text, parse_mode="Markdown")


print("Бот запущен и готов принимать оплату...")
bot.infinity_polling()
