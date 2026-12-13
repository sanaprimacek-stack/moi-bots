import os, telebot

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])

TEXT = """👋 <b>Привет! Добро пожаловать в Менти</b>

📌 <a href="https://t.me/rulesMenti">Правила</a>
💬 <a href="https://t.me/CHATMENTI">Второй чат</a>

Приятного общения ✨"""

@bot.message_handler(
    func=lambda m: m.is_automatic_forward,
    content_types=["text", "photo", "video", "document", "audio", "animation", "poll"])
def comment(message):
    bot.reply_to(message, TEXT, parse_mode="HTML",
                 disable_web_page_preview=True)

print("Бот запущен")
bot.infinity_polling()
