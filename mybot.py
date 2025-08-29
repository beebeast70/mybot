import telebot
import google.generativeai as genai

# এখানে আপনার টেলিগ্রাম বোটের টোকেন এবং জেমিনি এপিআই কী বসান
8257585603:AAF4SIweOrmSNgxkUsDgar9q2hS6L00TiaE = 'আপনার_টেলিগ্রাম_এপিআই_টোকেন'
AIzaSyAvAw1Pl906P6g6p5IwJPz_8nwrmXK1-DU = 'আপনার_জেমিনি_এপিআই_কি'

# জেমিনি এপিআই কনফিগার করুন
genai.configure(api_key=GEMINI_API_KEY)

# টেলিগ্রাম বোট ইনিশিয়ালাইজ করুন
bot = telebot.TeleBot(TELEGRAM_API_TOKEN)

# জেমিনি প্রো (Gemini Pro) মডেল ব্যবহার করা হচ্ছে
model = genai.GenerativeModel('gemini-pro')

# যখন কেউ মেসেজ পাঠাবে
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # ইউজারের মেসেজটি নিন
        user_message = message.text

        # জেমিনি মডেল দিয়ে উত্তর তৈরি করুন
        response = model.generate_content(user_message)
        bot_response = response.text
        
        # জেমিনির উত্তরটি ব্যবহারকারীকে পাঠান
        bot.send_message(message.chat.id, bot_response)
        
    except Exception as e:
        print(f"একটি সমস্যা হয়েছে: {e}")
        bot.send_message(message.chat.id, "দুঃখিত, এখন আমি আপনার অনুরোধের উত্তর দিতে পারছি না।")

# বোট চালু করুন
bot.polling()
