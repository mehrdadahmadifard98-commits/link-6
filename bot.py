import os
import telebot
from datetime import datetime, timedelta
import time

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = "@linkdoniboox"
PRICE_PER_AD = 10000  # قیمت هر تبلیغ ۵ دقیقه‌ای (تومان)

bot = telebot.TeleBot(TOKEN)

WELCOME_TEXT = """✨به بزرگترین لینکدونی (لینک باکس) در ایران خوش آمدید✨

📌برای ثبت لینک به صورت خودکار در بزرگترین و فعالترین لینکدونی ایران کافیست روی دکمه استارت بزنید💞

آدرس لینکدونی اصلی ما:
https://t.me/linkdoniboox
"""

# ذخیره پیام‌ها برای ارسال برنامه‌ریزی شده
scheduled_posts = []

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, WELCOME_TEXT)

@bot.message_handler(commands=['addpost'])
def add_post(message):
    if message.chat.type != "private":
        return
    try:
        post_text = message.text.split(" ", 1)[1]
    except:
        bot.reply_to(message, "❌ لطفا متن پست را بعد از دستور وارد کنید.\nمثال:\n/addpost متن پست")
        return

    send_time = datetime.now() + timedelta(minutes=5)
    scheduled_posts.append({"text": post_text, "time": send_time})
    bot.reply_to(message, f"✅ پست شما برای ارسال در {send_time.strftime('%H:%M:%S')} ثبت شد.")

def post_scheduler():
    while True:
        now = datetime.now()
        for post in scheduled_posts[:]:
            if now >= post["time"]:
                bot.send_message(CHANNEL_ID, post["text"])
                scheduled_posts.remove(post)
        time.sleep(10)

import threading
threading.Thread(target=post_scheduler, daemon=True).start()

print("🤖 Bot is running...")
bot.infinity_polling()
