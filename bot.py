import os
import telebot
import yt_dlp

# لێرەدا تۆکنی بۆتەکەت لە BotFather دەهێنیت و دای دەنێیت
TOKEN = os.getenv("BOT_TOKEN", "لێرە_تۆکنەکەت_دابنێ")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "بەخێربێیت! لینکی هەر ڤیدیۆیەکم بۆ بنێرە (تیک تۆک، ئینستاگرام، یوتیوب...) بۆت دادەبەزێنم.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text.strip()
    if not url.startswith("http"):
        bot.reply_to(message, "تکایە لینکێکی دروست بنێرە!")
        return

    msg = bot.reply_to(message, "⏳ کەمێک چاوەڕێ بکە، ڤیدیۆکە دادەگیرێت...")
    
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'outtmpl': 'video.mp4',
        'quiet': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video, caption="داگیراوە لە ڕێگەی بۆتی: @Greatesteyes_bot")
        
        bot.delete_message(message.chat.id, msg.message_id)
        if os.path.exists('video.mp4'):
            os.remove('video.mp4')
            
    except Exception as e:
        bot.edit_message_text("❌ ببوورە، نەتوانرا ئەم ڤیدیۆیە دابەزێنرێت. دڵنیابەرەوە کە لینکەکە گشتی (Public) یە.", message.chat.id, msg.message_id)

bot.polling(none_stop=True)
