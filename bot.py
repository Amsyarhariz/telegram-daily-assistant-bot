import telebot
import requests

# 1. PASTE YOUR TOKEN HERE (Keep the quotation marks!)
TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN_HERE'

# Initialize the bot
bot = telebot.TeleBot(TOKEN)

# 2. CREATE A COMMAND HANDLER FOR '/start'
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "Hello! 👋 I am your Personal Assistant Bot.\n"
        "I was built by a UiTM CS student.\n\n"
        "Try sending me this command: /jadual"
    )
    bot.reply_to(message, welcome_text)

# 3. CREATE A COMMAND HANDLER FOR '/jadual'
@bot.message_handler(commands=['jadual'])
def send_schedule(message):
    schedule_text = (
        "📚 **UiTM Class Schedule:**\n"
        "Sunday: CSC305 (8:00 AM - 10:00 AM), STA116 (12:00 AM - 14:00 PM) \n"
        "Monday: ITT300 (8:00 AM - 10:00 AM), ISP250 (14:00 PM - 16:00 PM), CSC264 (16:00 - 18:00 PM)\n"
        "Tuesday: CSC305 (8:00 AM - 10:00 AM), ITT300 (10:00 AM - 12:00 PM), ENT300 (12:00PM - 13:00PM)\n"
        "Wednesday: CSC264 (8:00 AM - 10:00 AM), STA116 (10:00 AM - 12:00 PM)\n"
        "Thursday: ENT300 (10:00 AM - 12:00 PM), ISP250 (12:00 PM - 14:00 PM), HGD344 (17:00 PM - 19:00 PM)\n"
    )
    bot.reply_to(message, schedule_text)

# --- NEW WEATHER COMMAND ---
@bot.message_handler(commands=['weather'])
def send_weather(message):
    bot.reply_to(message, "Fetching the latest weather for Jitra... ⏳")
    try:
        # We use wttr.in, a free API that returns simple text weather
        response = requests.get("https://wttr.in/Jitra?format=%C,+%t")
        weather_data = response.text
        bot.reply_to(message, f"🌤 Current weather in Jitra: {weather_data}")
    except:
        bot.reply_to(message, "Sorry, I couldn't connect to the weather server.")

# 4. START THE BOT
print("Bot is running... Waiting for messages!")
bot.infinity_polling()