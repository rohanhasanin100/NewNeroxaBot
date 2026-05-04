import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
import json
import os
import time
from datetime import datetime
import threading

# Bot configuration
BOT_TOKEN = "8691371811:AAHAQUI_FuUnZcKmxiEbsCAlaZjz9pYyBCQ"
ADMIN_ID = 8502686983

bot = telebot.TeleBot(BOT_TOKEN)

# Data files
USERS_FILE = "users.json"
TASKS_FILE = "tasks.json"
SUBMISSIONS_FILE = "submissions.json"
WITHDRAWS_FILE = "withdraws.json"
NEWS_FILE = "news.json"
SETTINGS_FILE = "settings.json"
BUTTONS_FILE = "buttons.json"
BANNED_FILE = "banned.json"

# Language translations
LANGUAGES = {
    'english': {
        'welcome': "👋 Welcome to Neroxa Tasks!",
        'earn_coins': "💰 Earn coins by completing tasks!",
        'how_to': "📌 How to work:\n1. Go to Tasks\n2. Complete task\n3. Submit Proof\n4. Get coins after admin approval",
        'tasks': "📋 Tasks",
        'balance': "💰 Balance",
        'referral': "👥 Referral",
        'withdraw': "💳 Withdraw",
        'news': "📢 News",
        'rules': "ℹ️ Rules",
        'start_task': "🚀 Start Task",
        'submit_proof': "📤 Submit Proof",
        'pending': "⏳ Status: Pending",
        'approved': "✅ Approved! You received {reward} coins",
        'rejected': "❌ Rejected. Reason: {reason}",
        'no_tasks': "No tasks available",
        'task_completed': "Task already completed!",
        'enter_screenshot': "Please send your screenshot as a photo",
        'submission_sent': "✅ Submission sent to admin for review",
        'insufficient_balance': "❌ Insufficient balance",
        'min_withdraw': "Minimum withdraw amount: {amount}",
        'withdraw_request': "Withdraw request sent!",
        'referral_bonus': "🎉 You earned {amount} coins from referral!",
        'referral_link': "Your referral link: {link}\nYou get {reward} coins per referral!",
        'rules_text': "📜 Rules:\n❌ Fake screenshot = BAN\n❌ Multiple account = BAN\n❌ Spam = BAN",
        'balance_amount': "💰 Your balance: {balance} coins",
        'coin_added': "✅ {amount} coins added! New balance: {balance}",
        'coin_removed': "❌ {amount} coins removed! New balance: {balance}",
        'banned': "🚫 You are banned from this bot",
        'custom_msg': "📝 {message}"
    },
    'bangla': {
        'welcome': "👋 Neroxa Tasks এ স্বাগতম!",
        'earn_coins': "💰 কাজ করে coin আয় করুন",
        'how_to': "📌 কিভাবে কাজ করবেন:\n1. Tasks এ যান\n2. Task complete করুন\n3. Submit Proof দিন\n4. Admin approve করলে coin পাবেন",
        'tasks': "📋 টাস্ক",
        'balance': "💰 ব্যালেন্স",
        'referral': "👥 রেফারেল",
        'withdraw': "💳 উইথড্র",
        'news': "📢 নিউজ",
        'rules': "ℹ️ নিয়ম",
        'start_task': "🚀 টাস্ক শুরু",
        'submit_proof': "📤 প্রমাণ জমা",
        'pending': "⏳ স্ট্যাটাস: অপেক্ষমাণ",
        'approved': "✅ অনুমোদিত! আপনি {reward} কয়েন পেয়েছেন",
        'rejected': "❌ বাতিল। কারণ: {reason}",
        'no_tasks': "কোন টাস্ক নেই",
        'task_completed': "টাস্ক ইতিমধ্যে সম্পন্ন হয়েছে!",
        'enter_screenshot': "দয়া করে আপনার স্ক্রিনশট পাঠান",
        'submission_sent': "✅ প্রশাসকের অনুমোদনের জন্য জমা দেওয়া হয়েছে",
        'insufficient_balance': "❌ পর্যাপ্ত ব্যালেন্স নেই",
        'min_withdraw': "ন্যূনতম উইথড্র এর পরিমাণ: {amount}",
        'withdraw_request': "উইথড্র অনুরোধ পাঠানো হয়েছে!",
        'referral_bonus': "🎉 আপনি রেফারেল থেকে {amount} কয়েন পেয়েছেন!",
        'referral_link': "আপনার রেফারেল লিংক: {link}\nআপনি প্রতি রেফারেলে {reward} কয়েন পাবেন!",
        'rules_text': "📜 নিয়মাবলী:\n❌ নকল স্ক্রিনশট = ব্যান\n❌ একাধিক একাউন্ট = ব্যান\n❌ স্প্যাম = ব্যান",
        'balance_amount': "💰 আপনার ব্যালেন্স: {balance} কয়েন",
        'coin_added': "✅ {amount} কয়েন যোগ হয়েছে! নতুন ব্যালেন্স: {balance}",
        'coin_removed': "❌ {amount} কয়েন কেটে নেওয়া হয়েছে! নতুন ব্যালেন্স: {balance}",
        'banned': "🚫 আপনি এই বট থেকে বanned হয়েছেন",
        'custom_msg': "📝 {message}"
    },
    'hindi': {
        'welcome': "👋 Neroxa Tasks में आपका स्वागत है!",
        'earn_coins': "💰 कार्य करके सिक्के कमाएं!",
        'how_to': "📌 कैसे काम करें:\n1. कार्य पर जाएं\n2. कार्य पूरा करें\n3. प्रमाण जमा करें\n4. एडमिन अनुमोदन के बाद सिक्के प्राप्त करें",
        'tasks': "📋 कार्य",
        'balance': "💰 बैलेंस",
        'referral': "👥 रेफरल",
        'withdraw': "💳 निकासी",
        'news': "📢 समाचार",
        'rules': "ℹ️ नियम",
        'start_task': "🚀 कार्य शुरू करें",
        'submit_proof': "📤 प्रमाण जमा करें",
        'pending': "⏳ स्थिति: लंबित",
        'approved': "✅ स्वीकृत! आपको {reward} सिक्के मिले",
        'rejected': "❌ अस्वीकृत। कारण: {reason}",
        'no_tasks': "कोई कार्य उपलब्ध नहीं",
        'task_completed': "कार्य पहले ही पूरा हो चुका है!",
        'enter_screenshot': "कृपया अपना स्क्रीनशॉट भेजें",
        'submission_sent': "✅ एडमिन अनुमोदन के लिए भेजा गया",
        'insufficient_balance': "❌ अपर्याप्त बैलेंस",
        'min_withdraw': "न्यूनतम निकासी राशि: {amount}",
        'withdraw_request': "निकासी अनुरोध भेजा गया!",
        'referral_bonus': "🎉 आपने रेफरल से {amount} सिक्के प्राप्त किए!",
        'referral_link': "आपका रेफरल लिंक: {link}\nआपको प्रति रेफरल {reward} सिक्के मिलेंगे!",
        'rules_text': "📜 नियम:\n❌ नकली स्क्रीनशॉट = प्रतिबंध\n❌ कई खाते = प्रतिबंध\n❌ स्पैम = प्रतिबंध",
        'balance_amount': "💰 आपका बैलेंस: {balance} सिक्के",
        'coin_added': "✅ {amount} सिक्के जोड़े गए! नया बैलेंस: {balance}",
        'coin_removed': "❌ {amount} सिक्के हटाए गए! नया बैलेंस: {balance}",
        'banned': "🚫 आप इस बॉट से प्रतिबंधित हैं",
        'custom_msg': "📝 {message}"
    },
    'urdu': {
        'welcome': "👋 نیروکسا ٹاسک میں خوش آمدید!",
        'earn_coins': "💰 کام کرکے سکے کمائیں!",
        'how_to': "📌 کیسے کام کریں:\n1. ٹاسک پر جائیں\n2. ٹاسک مکمل کریں\n3. ثبوت جمع کروائیں\n4. ایڈمن کی منظوری کے بعد سکے حاصل کریں",
        'tasks': "📋 ٹاسک",
        'balance': "💰 بیلنس",
        'referral': "👥 ریفرل",
        'withdraw': "💳 نکالنے",
        'news': "📢 خبریں",
        'rules': "ℹ️ قواعد",
        'start_task': "🚀 ٹاسک شروع کریں",
        'submit_proof': "📤 ثبوت جمع کروائیں",
        'pending': "⏳ حالت: زیر التواء",
        'approved': "✅ منظور! آپ کو {reward} سکے ملے",
        'rejected': "❌ مسترد۔ وجہ: {reason}",
        'no_tasks': "کوئی ٹاسک دستیاب نہیں",
        'task_completed': "ٹاسک پہلے ہی مکمل ہوچکا ہے!",
        'enter_screenshot': "براہ کرم اپنا اسکرین شاٹ بھیجیں",
        'submission_sent': "✅ ایڈمن کی منظوری کے لیے بھیج دیا گیا",
        'insufficient_balance': "❌ ناکافی بیلنس",
        'min_withdraw': "کم از کم نکالنے کی رقم: {amount}",
        'withdraw_request': "نکالنے کی درخواست بھیج دی گئی!",
        'referral_bonus': "🎉 آپ نے ریفرل سے {amount} سکے حاصل کیے!",
        'referral_link': "آپ کا ریفرل لنک: {link}\nآپ کو فی ریفرل {reward} سکے ملیں گے!",
        'rules_text': "📜 قواعد:\n❌ جعلی اسکرین شاٹ = پابندی\n❌ متعدد اکاؤنٹس = پابندی\n❌ سپیم = پابندی",
        'balance_amount': "💰 آپ کا بیلنس: {balance} سکے",
        'coin_added': "✅ {amount} سکے شامل کر دیے گئے! نیا بیلنس: {balance}",
        'coin_removed': "❌ {amount} سکے ہٹا دیے گئے! نیا بیلنس: {balance}",
        'banned': "🚫 آپ اس بوٹ سے پابند عائد ہیں",
        'custom_msg': "📝 {message}"
    }
}

# Default settings
DEFAULT_SETTINGS = {
    'referral_reward': 50,
    'min_withdraw': 100,
    'default_task_reward': 10,
    'language': 'bangla',
    'channels': [
        "https://t.me/NeroxaOfficial",
        "https://t.me/NeroxaUpdate"
    ]
}

# Initialize data files
def init_files():
    files = [USERS_FILE, TASKS_FILE, SUBMISSIONS_FILE, WITHDRAWS_FILE, NEWS_FILE, SETTINGS_FILE, BUTTONS_FILE, BANNED_FILE]
    for file in files:
        if not os.path.exists(file):
            with open(file, 'w') as f:
                if file == SETTINGS_FILE:
                    json.dump(DEFAULT_SETTINGS, f)
                elif file == TASKS_FILE:
                    json.dump([], f)
                elif file == BUTTONS_FILE:
                    json.dump([], f)
                elif file == NEWS_FILE:
                    json.dump([], f)
                elif file == USERS_FILE:
                    json.dump({}, f)
                else:
                    json.dump([], f)

init_files()

# Helper functions
def load_data(file):
    with open(file, 'r') as f:
        return json.load(f)

def save_data(file, data):
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)

def get_user_lang(user_id):
    users = load_data(USERS_FILE)
    user_id = str(user_id)
    if user_id in users and 'language' in users[user_id]:
        return users[user_id]['language']
    return load_data(SETTINGS_FILE)['language']

def get_text(user_id, key):
    lang = get_user_lang(user_id)
    return LANGUAGES[lang].get(key, LANGUAGES['bangla'][key])

def update_user_data(user_id, data):
    users = load_data(USERS_FILE)
    user_id = str(user_id)
    if user_id not in users:
        users[user_id] = {'balance': 0, 'completed_tasks': [], 'referrals': 0, 'language': 'bangla'}
    users[user_id].update(data)
    save_data(USERS_FILE, users)

def get_user_balance(user_id):
    users = load_data(USERS_FILE)
    return users.get(str(user_id), {}).get('balance', 0)

def add_coins(user_id, amount):
    users = load_data(USERS_FILE)
    user_id = str(user_id)
    if user_id not in users:
        users[user_id] = {'balance': 0, 'completed_tasks': [], 'referrals': 0, 'language': 'bangla'}
    users[user_id]['balance'] = users[user_id].get('balance', 0) + amount
    save_data(USERS_FILE, users)

def remove_coins(user_id, amount):
    users = load_data(USERS_FILE)
    user_id = str(user_id)
    if user_id in users:
        users[user_id]['balance'] = max(0, users[user_id].get('balance', 0) - amount)
        save_data(USERS_FILE, users)

def is_banned(user_id):
    banned = load_data(BANNED_FILE)
    return str(user_id) in banned

def get_main_menu(user_id):
    lang = get_user_lang(user_id)
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = load_data(BUTTONS_FILE)
    
    default_buttons = [
        get_text(user_id, 'tasks'), get_text(user_id, 'balance'),
        get_text(user_id, 'referral'), get_text(user_id, 'withdraw'),
        get_text(user_id, 'news'), get_text(user_id, 'rules')
    ]
    
    for btn in default_buttons:
        markup.add(KeyboardButton(btn))
    
    for btn in buttons:
        markup.add(KeyboardButton(btn['name']))
    
    return markup

def get_admin_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [
        "📊 Dashboard", "👥 Users Control", "📋 Tasks Control",
        "📤 Submissions", "💰 Coin Control", "💳 Withdraw Control",
        "📢 News Control", "🔘 Button Control", "⚙️ Settings",
        "🚫 Ban System", "🔙 Exit Admin"
    ]
    for btn in buttons:
        markup.add(KeyboardButton(btn))
    return markup

# Admin authentication
def is_admin(user_id):
    return user_id == ADMIN_ID

# Start command
@bot.message_handler(commands=['start'])
def start_command(message):
    user_id = message.from_user.id
    
    if is_banned(user_id):
        bot.reply_to(message, get_text(user_id, 'banned'))
        return
    
    # Check referral
    if len(message.text.split()) > 1:
        referrer_id = message.text.split()[1]
        if str(referrer_id) != str(user_id):
            settings = load_data(SETTINGS_FILE)
            reward = settings['referral_reward']
            add_coins(referrer_id, reward)
            bot.send_message(referrer_id, get_text(referrer_id, 'referral_bonus').format(amount=reward))
            
            users = load_data(USERS_FILE)
            if str(referrer_id) in users:
                users[str(referrer_id)]['referrals'] = users[str(referrer_id)].get('referrals', 0) + 1
                save_data(USERS_FILE, users)
    
    update_user_data(user_id, {'username': message.from_user.username})
    
    welcome_text = f"{get_text(user_id, 'welcome')}\n\n{get_text(user_id, 'earn_coins')}\n\n{get_text(user_id, 'how_to')}"
    bot.reply_to(message, welcome_text, reply_markup=get_main_menu(user_id))

# Language selection
@bot.message_handler(commands=['language'])
def change_language(message):
    user_id = message.from_user.id
    markup = InlineKeyboardMarkup()
    markup.row(
        InlineKeyboardButton("English", callback_data="lang_english"),
        InlineKeyboardButton("বাংলা", callback_data="lang_bangla")
    )
    markup.row(
        InlineKeyboardButton("हिन्दी", callback_data="lang_hindi"),
        InlineKeyboardButton("اردو", callback_data="lang_urdu")
    )
    bot.reply_to(message, "Select your language / আপনার ভাষা নির্বাচন করুন:", reply_markup=markup)

# Handle main menu buttons
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_id = message.from_user.id
    text = message.text
    
    if is_banned(user_id):
        bot.reply_to(message, get_text(user_id, 'banned'))
        return
    
    lang = get_user_lang(user_id)
    
    # Check for custom buttons
    buttons = load_data(BUTTONS_FILE)
    for btn in buttons:
        if text == btn['name']:
            handle_custom_button(user_id, btn)
            return
    
    if text == get_text(user_id, 'tasks'):
        show_tasks(message)
    elif text == get_text(user_id, 'balance'):
        balance = get_user_balance(user_id)
        bot.reply_to(message, get_text(user_id, 'balance_amount').format(balance=balance))
    elif text == get_text(user_id, 'referral'):
        bot_name = bot.get_me().username
        ref_link = f"https://t.me/{bot_name}?start={user_id}"
        settings = load_data(SETTINGS_FILE)
        bot.reply_to(message, get_text(user_id, 'referral_link').format(link=ref_link, reward=settings['referral_reward']))
    elif text == get_text(user_id, 'withdraw'):
        handle_withdraw(message)
    elif text == get_text(user_id, 'news'):
        show_news(message)
    elif text == get_text(user_id, 'rules'):
        bot.reply_to(message, get_text(user_id, 'rules_text'))
    elif is_admin(user_id) and text == "🔙 Exit Admin":
        bot.reply_to(message, "Exited Admin Panel", reply_markup=get_main_menu(user_id))
    elif is_admin(user_id) and text in ["📊 Dashboard", "👥 Users Control", "📋 Tasks Control", "📤 Submissions", 
                                          "💰 Coin Control", "💳 Withdraw Control", "📢 News Control", 
                                          "🔘 Button Control", "⚙️ Settings", "🚫 Ban System"]:
        handle_admin_panel(message, text)

def handle_custom_button(user_id, button):
    btn_type = button['type']
    value = button['value']
    
    if btn_type == 'message':
        bot.send_message(user_id, get_text(user_id, 'custom_msg').format(message=value))
    elif btn_type == 'link':
        bot.send_message(user_id, f"🔗 {value}")
    elif btn_type == 'reward':
        add_coins(user_id, int(value))
        bot.send_message(user_id, get_text(user_id, 'coin_added').format(amount=value, balance=get_user_balance(user_id)))
    elif btn_type == 'task':
        show_tasks_by_id(user_id, value)
    elif btn_type == 'command':
        if value == 'balance':
            balance = get_user_balance(user_id)
            bot.send_message(user_id, get_text(user_id, 'balance_amount').format(balance=balance))

def show_tasks(message):
    user_id = message.from_user.id
    tasks = load_data(TASKS_FILE)
    users = load_data(USERS_FILE)
    completed = users.get(str(user_id), {}).get('completed_tasks', [])
    
    if not tasks:
        bot.reply_to(message, get_text(user_id, 'no_tasks'))
        return
    
    for task in tasks:
        if task['id'] not in completed:
            markup = InlineKeyboardMarkup()
            markup.row(InlineKeyboardButton(get_text(user_id, 'start_task'), url=task['link']))
            markup.row(InlineKeyboardButton(get_text(user_id, 'submit_proof'), callback_data=f"submit_{task['id']}"))
            
            task_text = f"📋 {task['name']}\n\n📝 {task['description']}\n\n💰 Reward: {task['reward']} coins"
            bot.send_message(user_id, task_text, reply_markup=markup)

def show_tasks_by_id(user_id, task_id):
    tasks = load_data(TASKS_FILE)
    task = next((t for t in tasks if str(t['id']) == task_id), None)
    if task:
        markup = InlineKeyboardMarkup()
        markup.row(InlineKeyboardButton(get_text(user_id, 'start_task'), url=task['link']))
        markup.row(InlineKeyboardButton(get_text(user_id, 'submit_proof'), callback_data=f"submit_{task['id']}"))
        
        task_text = f"📋 {task['name']}\n\n📝 {task['description']}\n\n💰 Reward: {task['reward']} coins"
        bot.send_message(user_id, task_text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    user_id = call.from_user.id
    
    if is_banned(user_id):
        bot.answer_callback_query(call.id, get_text(user_id, 'banned'))
        return
    
    if call.data.startswith('submit_'):
        task_id = int(call.data.split('_')[1])
        users = load_data(USERS_FILE)
        user_data = users.get(str(user_id), {})
        completed = user_data.get('completed_tasks', [])
        
        if task_id in completed:
            bot.answer_callback_query(call.id, get_text(user_id, 'task_completed'))
            return
        
        # Store submission info
        submissions = load_data(SUBMISSIONS_FILE)
        submissions.append({
            'user_id': user_id,
            'task_id': task_id,
            'status': 'pending',
            'timestamp': datetime.now().isoformat()
        })
        save_data(SUBMISSIONS_FILE, submissions)
        
        bot.send_message(user_id, get_text(user_id, 'enter_screenshot'))
        bot.register_next_step_handler(call.message, process_screenshot, task_id)
        bot.answer_callback_query(call.id)
    
    elif call.data.startswith('lang_'):
        lang = call.data.split('_')[1]
        update_user_data(user_id, {'language': lang})
        bot.edit_message_text(f"Language changed to {lang}!", call.message.chat.id, call.message.message_id)
        bot.send_message(user_id, get_text(user_id, 'welcome'), reply_markup=get_main_menu(user_id))

def process_screenshot(message, task_id):
    user_id = message.from_user.id
    
    if message.photo:
        # Get file ID
        file_id = message.photo[-1].file_id
        
        # Update submission with screenshot
        submissions = load_data(SUBMISSIONS_FILE)
        for sub in reversed(submissions):
            if sub['user_id'] == user_id and sub['task_id'] == task_id and sub['status'] == 'pending':
                sub['screenshot'] = file_id
                sub['message_id'] = message.message_id
                break
        
        save_data(SUBMISSIONS_FILE, submissions)
        
        # Notify admin
        tasks = load_data(TASKS_FILE)
        task = next((t for t in tasks if t['id'] == task_id), None)
        
        admin_markup = InlineKeyboardMarkup()
        admin_markup.row(
            InlineKeyboardButton("✅ Approve", callback_data=f"approve_{user_id}_{task_id}"),
            InlineKeyboardButton("❌ Reject", callback_data=f"reject_{user_id}_{task_id}"),
            InlineKeyboardButton("✏️ Custom", callback_data=f"custom_{user_id}_{task_id}")
        )
        
        bot.send_photo(ADMIN_ID, file_id, 
                      caption=f"📝 New Submission\n👤 User: {user_id}\n📋 Task: {task['name'] if task else 'Unknown'}",
                      reply_markup=admin_markup)
        
        bot.reply_to(message, get_text(user_id, 'submission_sent'))
    else:
        bot.reply_to(message, get_text(user_id, 'enter_screenshot'))
        bot.register_next_step_handler(message, process_screenshot, task_id)

def handle_withdraw(message):
    user_id = message.from_user.id
    balance = get_user_balance(user_id)
    settings = load_data(SETTINGS_FILE)
    min_withdraw = settings['min_withdraw']
    
    if balance < min_withdraw:
        bot.reply_to(message, get_text(user_id, 'min_withdraw').format(amount=min_withdraw))
        return
    
    bot.reply_to(message, "Enter amount to withdraw:")
    bot.register_next_step_handler(message, process_withdraw_amount)

def process_withdraw_amount(message):
    user_id = message.from_user.id
    try:
        amount = int(message.text)
        balance = get_user_balance(user_id)
        settings = load_data(SETTINGS_FILE)
        
        if amount < settings['min_withdraw']:
            bot.reply_to(message, get_text(user_id, 'min_withdraw').format(amount=settings['min_withdraw']))
            return
        if amount > balance:
            bot.reply_to(message, get_text(user_id, 'insufficient_balance'))
            return
        
        # Create withdraw request
        withdraws = load_data(WITHDRAWS_FILE)
        withdraws.append({
            'id': len(withdraws) + 1,
            'user_id': user_id,
            'amount': amount,
            'status': 'pending',
            'timestamp': datetime.now().isoformat()
        })
        save_data(WITHDRAWS_FILE, withdraws)
        
        # Notify admin
        admin_markup = InlineKeyboardMarkup()
        admin_markup.row(
            InlineKeyboardButton("✅ Approve", callback_data=f"withdraw_approve_{user_id}_{amount}"),
            InlineKeyboardButton("❌ Reject", callback_data=f"withdraw_reject_{user_id}_{amount}")
        )
        
        bot.send_message(ADMIN_ID, f"💳 New Withdraw Request\n👤 User: {user_id}\n💰 Amount: {amount}", reply_markup=admin_markup)
        bot.reply_to(message, get_text(user_id, 'withdraw_request'))
        
    except ValueError:
        bot.reply_to(message, "Please enter a valid number")

def show_news(message):
    user_id = message.from_user.id
    news_list = load_data(NEWS_FILE)
    
    if not news_list:
        bot.reply_to(message, "No news available")
        return
    
    for news in news_list[-5:]:  # Show last 5 news
        bot.reply_to(message, f"📢 {news['title']}\n\n{news['content']}\n\n📅 {news['timestamp']}")

def handle_admin_panel(message, option):
    user_id = message.from_user.id
    
    if option == "📊 Dashboard":
        users = load_data(USERS_FILE)
        tasks = load_data(TASKS_FILE)
        submissions = load_data(SUBMISSIONS_FILE)
        withdraws = load_data(WITHDRAWS_FILE)
        
        total_users = len(users)
        total_tasks = len(tasks)
        pending_submissions = len([s for s in submissions if s['status'] == 'pending'])
        pending_withdraws = len([w for w in withdraws if w['status'] == 'pending'])
        total_coins = sum(u.get('balance', 0) for u in users.values())
        
        dashboard = f"📊 DASHBOARD\n\n👥 Total Users: {total_users}\n📋 Total Tasks: {total_tasks}\n⏳ Pending Submissions: {pending_submissions}\n💳 Pending Withdraws: {pending_withdraws}\n💰 Total Coins in System: {total_coins}"
        bot.reply_to(message, dashboard)
    
    elif option == "👥 Users Control":
        users = load_data(USERS_FILE)
        user_list = "\n".join([f"👤 {uid}: {u.get('balance', 0)} coins | Referrals: {u.get('referrals', 0)}" for uid, u in list(users.items())[:10]])
        bot.reply_to(message, f"📋 USERS (first 10)\n\n{user_list}\n\nSend /manage_user [user_id] to manage")
    
    elif option == "📋 Tasks Control":
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("➕ Add Task", callback_data="admin_add_task"),
            InlineKeyboardButton("✏️ Edit Task", callback_data="admin_edit_task"),
            InlineKeyboardButton("❌ Delete Task", callback_data="admin_delete_task")
        )
        bot.reply_to(message, "📋 Task Control Panel", reply_markup=markup)
    
    elif option == "📤 Submissions":
        submissions = load_data(SUBMISSIONS_FILE)
        pending = [s for s in submissions if s['status'] == 'pending']
        
        if not pending:
            bot.reply_to(message, "No pending submissions")
            return
        
        for sub in pending[:5]:
            tasks = load_data(TASKS_FILE)
            task = next((t for t in tasks if t['id'] == sub['task_id']), None)
            
            admin_markup = InlineKeyboardMarkup()
            admin_markup.row(
                InlineKeyboardButton("✅ Approve", callback_data=f"approve_{sub['user_id']}_{sub['task_id']}"),
                InlineKeyboardButton("❌ Reject", callback_data=f"reject_{sub['user_id']}_{sub['task_id']}"),
                InlineKeyboardButton("✏️ Custom", callback_data=f"custom_{sub['user_id']}_{sub['task_id']}")
            )
            
            bot.send_photo(ADMIN_ID, sub.get('screenshot', ''), 
                          caption=f"👤 User: {sub['user_id']}\n📋 Task: {task['name'] if task else 'Unknown'}",
                          reply_markup=admin_markup)
    
    elif option == "💰 Coin Control":
        bot.reply_to(message, "Send: /add_coin [user_id] [amount] - Add coins\n/remove_coin [user_id] [amount] - Remove coins")
    
    elif option == "💳 Withdraw Control":
        withdraws = load_data(WITHDRAWS_FILE)
        pending = [w for w in withdraws if w['status'] == 'pending']
        
        if not pending:
            bot.reply_to(message, "No pending withdraw requests")
            return
        
        for w in pending:
            markup = InlineKeyboardMarkup()
            markup.row(
                InlineKeyboardButton("✅ Approve", callback_data=f"withdraw_approve_{w['user_id']}_{w['amount']}"),
                InlineKeyboardButton("❌ Reject", callback_data=f"withdraw_reject_{w['user_id']}_{w['amount']}")
            )
            bot.send_message(ADMIN_ID, f"💳 Withdraw Request\n👤 User: {w['user_id']}\n💰 Amount: {w['amount']}", reply_markup=markup)
    
    elif option == "📢 News Control":
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("➕ Add News", callback_data="admin_add_news"),
            InlineKeyboardButton("✏️ Edit News", callback_data="admin_edit_news"),
            InlineKeyboardButton("❌ Delete News", callback_data="admin_delete_news")
        )
        bot.reply_to(message, "📢 News Control Panel", reply_markup=markup)
    
    elif option == "🔘 Button Control":
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("➕ Add Button", callback_data="admin_add_button"),
            InlineKeyboardButton("✏️ Edit Button", callback_data="admin_edit_button"),
            InlineKeyboardButton("❌ Delete Button", callback_data="admin_delete_button")
        )
        bot.reply_to(message, "🔘 Custom Button Control", reply_markup=markup)
    
    elif option == "⚙️ Settings":
        settings = load_data(SETTINGS_FILE)
        settings_text = f"⚙️ CURRENT SETTINGS\n\n💰 Referral Reward: {settings['referral_reward']}\n💳 Minimum Withdraw: {settings['min_withdraw']}\n🎯 Default Task Reward: {settings['default_task_reward']}\n🌐 Language: {settings['language']}\n\nSend:\n/edit_setting referral_reward [value]\n/edit_setting min_withdraw [value]\n/edit_setting default_task_reward [value]"
        bot.reply_to(message, settings_text)
    
    elif option == "🚫 Ban System":
        bot.reply_to(message, "Send: /ban [user_id] - Ban user\n/unban [user_id] - Unban user")

# Admin command handlers
@bot.message_handler(commands=['add_coin'])
def add_coin_command(message):
    if not is_admin(message.from_user.id):
        return
    
    try:
        _, user_id, amount = message.text.split()
        user_id = int(user_id)
        amount = int(amount)
        add_coins(user_id, amount)
        bot.reply_to(message, f"✅ Added {amount} coins to user {user_id}")
    except:
        bot.reply_to(message, "Usage: /add_coin [user_id] [amount]")

@bot.message_handler(commands=['remove_coin'])
def remove_coin_command(message):
    if not is_admin(message.from_user.id):
        return
    
    try:
        _, user_id, amount = message.text.split()
        user_id = int(user_id)
        amount = int(amount)
        remove_coins(user_id, amount)
        bot.reply_to(message, f"❌ Removed {amount} coins from user {user_id}")
    except:
        bot.reply_to(message, "Usage: /remove_coin [user_id] [amount]")

@bot.message_handler(commands=['ban'])
def ban_user(message):
    if not is_admin(message.from_user.id):
        return
    
    try:
        _, user_id = message.text.split()
        banned = load_data(BANNED_FILE)
        banned.append(str(user_id))
        save_data(BANNED_FILE, banned)
        bot.reply_to(message, f"🚫 Banned user {user_id}")
    except:
        bot.reply_to(message, "Usage: /ban [user_id]")

@bot.message_handler(commands=['unban'])
def unban_user(message):
    if not is_admin(message.from_user.id):
        return
    
    try:
        _, user_id = message.text.split()
        banned = load_data(BANNED_FILE)
        if str(user_id) in banned:
            banned.remove(str(user_id))
            save_data(BANNED_FILE, banned)
            bot.reply_to(message, f"✅ Unbanned user {user_id}")
    except:
        bot.reply_to(message, "Usage: /unban [user_id]")

@bot.message_handler(commands=['edit_setting'])
def edit_setting(message):
    if not is_admin(message.from_user.id):
        return
    
    try:
        _, key, value = message.text.split()
        settings = load_data(SETTINGS_FILE)
        if key in settings:
            if key in ['referral_reward', 'min_withdraw', 'default_task_reward']:
                settings[key] = int(value)
            else:
                settings[key] = value
            save_data(SETTINGS_FILE, settings)
            bot.reply_to(message, f"✅ Updated {key} to {value}")
    except:
        bot.reply_to(message, "Usage: /edit_setting [key] [value]")

# Admin callback handlers
@bot.callback_query_handler(func=lambda call: call.data.startswith('admin_'))
def handle_admin_callbacks(call):
    if not is_admin(call.from_user.id):
        bot.answer_callback_query(call.id, "Admin only!")
        return
    
    action = call.data.replace('admin_', '')
    
    if action == 'add_task':
        bot.send_message(call.message.chat.id, "📝 Step 1/5: Enter Task Name:")
        bot.register_next_step_handler(call.message, add_task_name, {})
    
    elif action == 'add_news':
        bot.send_message(call.message.chat.id, "📢 Enter News Title:")
        bot.register_next_step_handler(call.message, add_news_title)
    
    elif action == 'add_button':
        bot.send_message(call.message.chat.id, "🔘 Step 1/4: Enter Button Name:")
        bot.register_next_step_handler(call.message, add_button_name, {})
    
    elif action == 'delete_task':
        tasks = load_data(TASKS_FILE)
        if not tasks:
            bot.send_message(call.message.chat.id, "No tasks to delete")
            return
        
        markup = InlineKeyboardMarkup()
        for task in tasks:
            markup.add(InlineKeyboardButton(f"❌ {task['name']}", callback_data=f"delete_task_{task['id']}"))
        bot.send_message(call.message.chat.id, "Select task to delete:", reply_markup=markup)

def add_task_name(message, task_data):
    task_data['name'] = message.text
    bot.send_message(message.chat.id, "📝 Step 2/5: Enter Description:")
    bot.register_next_step_handler(message, add_task_desc, task_data)

def add_task_desc(message, task_data):
    task_data['description'] = message.text
    bot.send_message(message.chat.id, "📝 Step 3/5: Enter Link:")
    bot.register_next_step_handler(message, add_task_link, task_data)

def add_task_link(message, task_data):
    task_data['link'] = message.text
    bot.send_message(message.chat.id, "📝 Step 4/5: Enter Reward (coins):")
    bot.register_next_step_handler(message, add_task_reward, task_data)

def add_task_reward(message, task_data):
    try:
        task_data['reward'] = int(message.text)
        tasks = load_data(TASKS_FILE)
        task_id = len(tasks) + 1
        task_data['id'] = task_id
        
        confirm_text = f"✅ Confirm Task:\n\nName: {task_data['name']}\nDescription: {task_data['description']}\nLink: {task_data['link']}\nReward: {task_data['reward']}"
        
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("✅ Confirm", callback_data=f"confirm_task_{task_id}"),
            InlineKeyboardButton("❌ Cancel", callback_data="cancel_task")
        )
        
        # Store temp data
        temp_task = task_data.copy()
        save_data("temp_task.json", temp_task)
        
        bot.send_message(message.chat.id, confirm_text, reply_markup=markup)
    except:
        bot.send_message(message.chat.id, "Please enter a valid number")

def add_news_title(message):
    title = message.text
    bot.send_message(message.chat.id, "📢 Enter News Content:")
    bot.register_next_step_handler(message, add_news_content, title)

def add_news_content(message, title):
    content = message.text
    news_list = load_data(NEWS_FILE)
    news_list.append({
        'id': len(news_list) + 1,
        'title': title,
        'content': content,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_data(NEWS_FILE, news_list)
    
    # Broadcast to all users
    users = load_data(USERS_FILE)
    for user_id in users:
        try:
            bot.send_message(int(user_id), f"📢 NEW NEWS\n\n{title}\n\n{content}")
        except:
            pass
    
    bot.send_message(message.chat.id, "✅ News added and broadcasted!")

def add_button_name(message, button_data):
    button_data['name'] = message.text
    markup = InlineKeyboardMarkup()
    markup.row(
        InlineKeyboardButton("message", callback_data="btn_type_message"),
        InlineKeyboardButton("link", callback_data="btn_type_link"),
        InlineKeyboardButton("reward", callback_data="btn_type_reward"),
        InlineKeyboardButton("task", callback_data="btn_type_task"),
        InlineKeyboardButton("command", callback_data="btn_type_command")
    )
    bot.send_message(message.chat.id, "🔘 Step 2/4: Select Button Type:", reply_markup=markup)
    bot.register_next_step_handler(message, add_button_type, button_data)

def add_button_type(message, button_data):
    # This will be handled by callback
    pass

@bot.callback_query_handler(func=lambda call: call.data.startswith('btn_type_'))
def handle_button_type(call):
    btn_type = call.data.replace('btn_type_', '')
    button_data = {}
    button_data['type'] = btn_type
    
    if btn_type == 'message':
        bot.send_message(call.message.chat.id, "🔘 Step 3/4: Enter Message to Show:")
        bot.register_next_step_handler(call.message, add_button_value, button_data)
    elif btn_type == 'link':
        bot.send_message(call.message.chat.id, "🔘 Step 3/4: Enter URL:")
        bot.register_next_step_handler(call.message, add_button_value, button_data)
    elif btn_type == 'reward':
        bot.send_message(call.message.chat.id, "🔘 Step 3/4: Enter Coin Amount:")
        bot.register_next_step_handler(call.message, add_button_value, button_data)
    elif btn_type == 'task':
        tasks = load_data(TASKS_FILE)
        if tasks:
            markup = InlineKeyboardMarkup()
            for task in tasks:
                markup.add(InlineKeyboardButton(task['name'], callback_data=f"btn_task_{task['id']}"))
            bot.send_message(call.message.chat.id, "Select task:", reply_markup=markup)
        else:
            bot.send_message(call.message.chat.id, "No tasks available")
    elif btn_type == 'command':
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("balance", callback_data="btn_cmd_balance"),
            InlineKeyboardButton("tasks", callback_data="btn_cmd_tasks")
        )
        bot.send_message(call.message.chat.id, "Select command:", reply_markup=markup)

def add_button_value(message, button_data):
    button_data['value'] = message.text
    
    buttons = load_data(BUTTONS_FILE)
    buttons.append({
        'id': len(buttons) + 1,
        'name': button_data['name'],
        'type': button_data['type'],
        'value': button_data['value']
    })
    save_data(BUTTONS_FILE, buttons)
    
    bot.send_message(message.chat.id, f"✅ Button '{button_data['name']}' added successfully!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('confirm_task_'))
def confirm_task(call):
    task_id = int(call.data.split('_')[2])
    task_data = load_data("temp_task.json")
    task_data['id'] = task_id
    
    tasks = load_data(TASKS_FILE)
    tasks.append(task_data)
    save_data(TASKS_FILE, tasks)
    
    bot.edit_message_text("✅ Task added successfully!", call.message.chat.id, call.message.message_id)
    os.remove("temp_task.json")

@bot.callback_query_handler(func=lambda call: call.data.startswith('delete_task_'))
def delete_task(call):
    task_id = int(call.data.split('_')[2])
    tasks = load_data(TASKS_FILE)
    tasks = [t for t in tasks if t['id'] != task_id]
    save_data(TASKS_FILE, tasks)
    bot.edit_message_text("✅ Task deleted!", call.message.chat.id, call.message.message_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('approve_'))
def approve_submission(call):
    _, user_id, task_id = call.data.split('_')
    user_id = int(user_id)
    task_id = int(task_id)
    
    tasks = load_data(TASKS_FILE)
    task = next((t for t in tasks if t['id'] == task_id), None)
    
    if task:
        add_coins(user_id, task['reward'])
        
        users = load_data(USERS_FILE)
        if str(user_id) in users:
            if 'completed_tasks' not in users[str(user_id)]:
                users[str(user_id)]['completed_tasks'] = []
            users[str(user_id)]['completed_tasks'].append(task_id)
            save_data(USERS_FILE, users)
        
        bot.send_message(user_id, get_text(user_id, 'approved').format(reward=task['reward']))
        
        # Update submission status
        submissions = load_data(SUBMISSIONS_FILE)
        for sub in submissions:
            if sub['user_id'] == user_id and sub['task_id'] == task_id and sub['status'] == 'pending':
                sub['status'] = 'approved'
                break
        save_data(SUBMISSIONS_FILE, submissions)
        
        bot.edit_message_caption(call.message.chat.id, call.message.message_id, 
                                caption=f"✅ Approved!\nUser: {user_id}\nTask: {task['name']}")
    
    bot.answer_callback_query(call.id, "Task approved!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('reject_'))
def reject_submission(call):
    _, user_id, task_id = call.data.split('_')
    user_id = int(user_id)
    task_id = int(task_id)
    
    bot.send_message(user_id, get_text(user_id, 'rejected').format(reason="Invalid proof"))
    
    # Update submission status
    submissions = load_data(SUBMISSIONS_FILE)
    for sub in submissions:
        if sub['user_id'] == user_id and sub['task_id'] == task_id and sub['status'] == 'pending':
            sub['status'] = 'rejected'
            break
    save_data(SUBMISSIONS_FILE, submissions)
    
    bot.edit_message_caption(call.message.chat.id, call.message.message_id, 
                            caption=f"❌ Rejected!\nUser: {user_id}\nTask ID: {task_id}")
    bot.answer_callback_query(call.id, "Task rejected!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('custom_'))
def custom_reply(call):
    _, user_id, task_id = call.data.split('_')
    user_id = int(user_id)
    task_id = int(task_id)
    
    bot.send_message(call.message.chat.id, "📝 Enter custom message for user:")
    bot.register_next_step_handler(call.message, send_custom_message, user_id, task_id)

def send_custom_message(message, user_id, task_id):
    custom_msg = message.text
    bot.send_message(user_id, get_text(user_id, 'custom_msg').format(message=custom_msg))
    
    # Update submission status
    submissions = load_data(SUBMISSIONS_FILE)
    for sub in submissions:
        if sub['user_id'] == user_id and sub['task_id'] == task_id and sub['status'] == 'pending':
            sub['status'] = 'rejected_with_msg'
            break
    save_data(SUBMISSIONS_FILE, submissions)
    
    bot.send_message(message.chat.id, "✅ Custom message sent!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('withdraw_approve_'))
def approve_withdraw(call):
    _, user_id, amount = call.data.split('_')
    user_id = int(user_id)
    amount = int(amount)
    
    remove_coins(user_id, amount)
    
    # Update withdraw status
    withdraws = load_data(WITHDRAWS_FILE)
    for w in withdraws:
        if w['user_id'] == user_id and w['amount'] == amount and w['status'] == 'pending':
            w['status'] = 'approved'
            break
    save_data(WITHDRAWS_FILE, withdraws)
    
    bot.send_message(user_id, f"✅ Your withdraw request of {amount} coins has been approved!")
    bot.edit_message_text(f"✅ Approved withdraw of {amount} coins to user {user_id}", 
                         call.message.chat.id, call.message.message_id)
    bot.answer_callback_query(call.id, "Withdraw approved!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('withdraw_reject_'))
def reject_withdraw(call):
    _, user_id, amount = call.data.split('_')
    user_id = int(user_id)
    amount = int(amount)
    
    # Update withdraw status
    withdraws = load_data(WITHDRAWS_FILE)
    for w in withdraws:
        if w['user_id'] == user_id and w['amount'] == amount and w['status'] == 'pending':
            w['status'] = 'rejected'
            break
    save_data(WITHDRAWS_FILE, withdraws)
    
    bot.send_message(user_id, f"❌ Your withdraw request of {amount} coins has been rejected!")
    bot.edit_message_text(f"❌ Rejected withdraw of {amount} coins for user {user_id}", 
                         call.message.chat.id, call.message.message_id)
    bot.answer_callback_query(call.id, "Withdraw rejected!")

# Start bot with error handling
def start_bot():
    while True:
        try:
            print("🤖 Neroxa Tasks Bot is starting...")
            print(f"✅ Bot token configured: {BOT_TOKEN[:10]}...")
            print(f"👑 Admin ID: {ADMIN_ID}")
            bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e:
            print(f"❌ Error: {e}")
            print("🔄 Restarting bot in 5 seconds...")
            time.sleep(5)

if __name__ == "__main__":
    print("🚀 Starting Neroxa Tasks Bot...")
    print("📋 Features: Task Management, Referral System, Withdraw System")
    print("🔧 Admin Panel with Full Control")
    print("🌐 Multi-language Support (English, Bengali, Hindi, Urdu)")
    start_bot()
