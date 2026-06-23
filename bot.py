import telebot
import requests
import json
import time
import os
import threading
from flask import Flask
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ============== কনফিগারেশন ==============
BOT_TOKEN = os.environ.get("BOT_TOKEN") or "8652818018:AAHV1HqB0cias669mAjOh4b-sCZAEFYxXW0"
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)
user_data = {}

# ============== API প্রোভাইডার লিস্ট ==============
EMAIL_PROVIDERS = {
    "mail_tm": {"name": "Mail.tm", "func": None},
    "temp_mail_org": {"name": "Temp-Mail.org", "func": None},
    "1secmail": {"name": "1secmail", "func": None},
    "guerrilla_mail": {"name": "Guerrilla Mail", "func": None},
    "emailnator": {"name": "Emailnator", "func": None},
    "gmailnator": {"name": "GmailNator", "func": None},
    "inboxkitten": {"name": "Inboxkitten", "func": None},
    "tempmail_lol": {"name": "TempMail.lol", "func": None},
    "getnada": {"name": "GetNada", "func": None},
    "mohmal": {"name": "Mohmal", "func": None},
    "tempmailo": {"name": "TempMailo", "func": None},
    "emailondeck": {"name": "EmailOnDeck", "func": None},
}

PHONE_PROVIDERS = {
    "receivesms_me": {"name": "Receivesms.me", "func": None},
    "quackr": {"name": "Quackr (Free)", "func": None},
    "temp_number_com": {"name": "Temp-Number.com", "func": None},
    "receive_smss": {"name": "Receive-smss.com", "func": None},
}

# ============== ইমেইল API ফাংশন ==============
def create_mail_tm():
    try:
        resp = requests.post("https://api.mail.tm/accounts", json={
            "address": f"user{int(time.time())}@mail.tm",
            "password": "Temp@123"
        }, timeout=10)
        if resp.status_code == 201:
            data = resp.json()
            return data["address"], data["id"]
    except: pass
    return None, None

def get_mail_tm_inbox(account_id):
    try:
        resp = requests.get(f"https://api.mail.tm/messages/{account_id}", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except: pass
    return None

def create_temp_mail_org():
    try:
        resp = requests.get("https://api.temp-mail.org/request/domains/format/json", timeout=10)
        if resp.status_code == 200:
            domains = resp.json()
            domain = domains[0] if domains else "temp-mail.org"
            email = f"user{int(time.time())}@{domain}"
            return email, email.split('@')[0]
    except: pass
    return None, None

def get_temp_mail_org_inbox(email_prefix):
    try:
        resp = requests.get(f"https://api.temp-mail.org/request/mail/id/{email_prefix}/format/json", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except: pass
    return None

def create_1secmail():
    try:
        resp = requests.get("https://www.1secmail.com/api/v1/?action=genRandomMailbox&count=1", timeout=10)
        if resp.status_code == 200:
            email = resp.json()[0]
            return email, email.split('@')[0]
    except: pass
    return None, None

def get_1secmail_inbox(email_prefix):
    try:
        resp = requests.get(f"https://www.1secmail.com/api/v1/?action=getMessages&login={email_prefix}&domain=1secmail.com", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except: pass
    return None

def create_guerrilla_mail():
    try:
        resp = requests.get("https://api.guerrillamail.com/ajax.php?f=get_email_address", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return data.get("email_addr"), data.get("sid_token")
    except: pass
    return None, None

def get_guerrilla_mail_inbox(sid):
    try:
        resp = requests.get(f"https://api.guerrillamail.com/ajax.php?f=fetch_email&sid_token={sid}", timeout=10)
        if resp.status_code == 200:
            return resp.json().get("list", [])
    except: pass
    return None

def create_emailnator():
    try:
        resp = requests.post("https://api.emailnator.com/generate-email", timeout=10)
        if resp.status_code == 200:
            return resp.json().get("email"), None
    except: pass
    return None, None

def get_emailnator_inbox(email):
    try:
        resp = requests.post("https://api.emailnator.com/message-list", json={"email": email}, timeout=10)
        if resp.status_code == 200:
            return resp.json().get("messages", [])
    except: pass
    return None

# ============== ফোন API ফাংশন ==============
def create_receivesms_me():
    try:
        resp = requests.get("https://receivesms.me/api/get-number.php", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return data.get("number"), data.get("id")
    except: pass
    return None, None

def get_receivesms_me_inbox(session_id):
    try:
        resp = requests.get(f"https://receivesms.me/api/get-messages.php?id={session_id}", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except: pass
    return None

def create_quackr():
    try:
        resp = requests.get("https://quackr.io/api/v1/numbers", timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            if data and len(data) > 0:
                return data[0]["number"], data[0]["id"]
    except: pass
    return None, None

def get_quackr_inbox(session_id):
    try:
        resp = requests.get(f"https://quackr.io/api/v1/messages/{session_id}", timeout=10)
        if resp.status_code == 200:
            return resp.json()
    except: pass
    return None

# ============== সার্ভার সিলেক্ট ফাংশন ==============
def get_email_providers_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=3)
    buttons = []
    for key, provider in list(EMAIL_PROVIDERS.items())[:12]:
        buttons.append(InlineKeyboardButton(provider["name"], callback_data=f"email_{key}"))
    keyboard.add(*buttons)
    keyboard.add(InlineKeyboardButton("🔙 Back", callback_data="back_main"))
    return keyboard

def get_phone_providers_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=2)
    buttons = []
    for key, provider in PHONE_PROVIDERS.items():
        buttons.append(InlineKeyboardButton(provider["name"], callback_data=f"phone_{key}"))
    keyboard.add(*buttons)
    keyboard.add(InlineKeyboardButton("🔙 Back", callback_data="back_main"))
    return keyboard

def get_main_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("📧 Temp Mail", callback_data="select_email"),
        InlineKeyboardButton("📱 Temp Phone", callback_data="select_phone"),
        InlineKeyboardButton("📬 Check Inbox", callback_data="check_inbox"),
        InlineKeyboardButton("🧹 Clear Data", callback_data="clear_data")
    )
    return keyboard

# ============== বট কমান্ড ==============
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, 
        "🤖 *Temp Service Bot v3.0*\n\n"
        "📌 ২০+ ফ্রি সার্ভিস থেকে বেছে নিন!\n"
        "নিচের বাটন ব্যবহার করে সার্ভিস সিলেক্ট করুন:",
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    
    if call.data == "select_email":
        bot.edit_message_text("📧 *ইমেইল সার্ভিস সিলেক্ট করুন:*", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_email_providers_keyboard())
    
    elif call.data == "select_phone":
        bot.edit_message_text("📱 *ফোন সার্ভিস সিলেক্ট করুন:*", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_phone_providers_keyboard())
    
    elif call.data.startswith("email_"):
        provider_key = call.data.replace("email_", "")
        chat_id = call.message.chat.id
        
        # ইমেইল জেনারেট
        email, acc_id = create_temp_mail(provider_key)
        if email:
            user_data[chat_id] = {"type": "email", "provider": provider_key, "email": email, "id": acc_id}
            bot.edit_message_text(f"✅ *{EMAIL_PROVIDERS[provider_key]['name']}*\n\n📧 `{email}`\n\n/inbox দিয়ে চেক করুন।", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
        else:
            bot.edit_message_text(f"❌ {EMAIL_PROVIDERS[provider_key]['name']} ব্যর্থ। অন্য সার্ভিস চেষ্টা করুন।", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
    
    elif call.data.startswith("phone_"):
        provider_key = call.data.replace("phone_", "")
        chat_id = call.message.chat.id
        
        number, sid = create_temp_phone(provider_key)
        if number:
            user_data[chat_id] = {"type": "phone", "provider": provider_key, "number": number, "id": sid}
            bot.edit_message_text(f"✅ *{PHONE_PROVIDERS[provider_key]['name']}*\n\n📱 `{number}`\n\nSMS এলে /inbox দিন।", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
        else:
            bot.edit_message_text(f"❌ {PHONE_PROVIDERS[provider_key]['name']} ব্যর্থ। অন্য সার্ভিস চেষ্টা করুন।", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
    
    elif call.data == "check_inbox":
        data = user_data.get(chat_id)
        if not data:
            bot.answer_callback_query(call.id, "⚠️ আগে সার্ভিস সিলেক্ট করুন!", show_alert=True)
            return
        # ইনবক্স চেক করে রিপ্লাই দেবে
        check_inbox(call.message)
    
    elif call.data == "clear_data":
        if chat_id in user_data:
            del user_data[chat_id]
        bot.edit_message_text("🧹 ডেটা মুছে ফেলা হয়েছে।", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
    
    elif call.data == "back_main":
        bot.edit_message_text("🏠 *মেইন মেনু*", chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=get_main_keyboard())
    
    bot.answer_callback_query(call.id)

# ============== ইনবক্স চেক ==============
@bot.message_handler(commands=['inbox'])
def cmd_inbox(message):
    check_inbox(message)

def check_inbox(message):
    chat_id = message.chat.id
    data = user_data.get(chat_id)
    if not data:
        bot.reply_to(message, "⚠️ আগে /start দিয়ে সার্ভিস সিলেক্ট করুন।", reply_markup=get_main_keyboard())
        return

    if data["type"] == "email":
        msgs = get_temp_mail_inbox(data["provider"], data.get("id"), data.get("email"))
        if msgs and len(msgs) > 0:
            reply = "📬 *ইনবক্স*\n\n"
            for m in msgs[:5]:
                subject = m.get('subject', 'No Subject')
                body = m.get('text', m.get('body', m.get('mail_text_only', '')))[:200]
                reply += f"✉️ *{subject}*\n{body}...\n\n"
            bot.reply_to(message, reply, parse_mode="Markdown")
        else:
            bot.reply_to(message, "📭 কোনো মেসেজ নেই।")
    
    elif data["type"] == "phone":
        sms_list = get_temp_phone_inbox(data["provider"], data.get("id"))
        if sms_list and len(sms_list) > 0:
            reply = "📱 *SMS ইনবক্স*\n\n"
            for sms in sms_list[:5]:
                sender = sms.get('from', sms.get('sender', 'Unknown'))
                msg = sms.get('message', sms.get('text', ''))[:200]
                reply += f"📩 *{sender}*\n{msg}\n\n"
            bot.reply_to(message, reply, parse_mode="Markdown")
        else:
            bot.reply_to(message, "📭 কোনো SMS পাওয়া যায়নি।")

# ============== ইমেইল প্রোভাইডার ফাংশন ম্যাপিং ==============
def create_temp_mail(provider):
    providers = {
        "mail_tm": create_mail_tm,
        "temp_mail_org": create_temp_mail_org,
        "1secmail": create_1secmail,
        "guerrilla_mail": create_guerrilla_mail,
        "emailnator": create_emailnator,
        "gmailnator": create_emailnator,  # একই API ব্যবহার করছে
    }
    return providers.get(provider, create_mail_tm)()

def get_temp_mail_inbox(provider, acc_id, email):
    providers = {
        "mail_tm": get_mail_tm_inbox,
        "temp_mail_org": get_temp_mail_org_inbox,
        "1secmail": get_1secmail_inbox,
        "guerrilla_mail": get_guerrilla_mail_inbox,
        "emailnator": get_emailnator_inbox,
        "gmailnator": get_emailnator_inbox,
    }
    func = providers.get(provider)
    if provider in ["mail_tm", "guerrilla_mail"]:
        return func(acc_id) if func else None
    elif provider in ["temp_mail_org", "1secmail"]:
        return func(email.split('@')[0]) if func else None
    elif provider in ["emailnator", "gmailnator"]:
        return func(email) if func else None
    return None

def create_temp_phone(provider):
    providers = {
        "receivesms_me": create_receivesms_me,
        "quackr": create_quackr,
        "temp_number_com": create_receivesms_me,  # একই প্যাটার্ন
        "receive_smss": create_receivesms_me,
    }
    return providers.get(provider, create_receivesms_me)()

def get_temp_phone_inbox(provider, sid):
    providers = {
        "receivesms_me": get_receivesms_me_inbox,
        "quackr": get_quackr_inbox,
        "temp_number_com": get_receivesms_me_inbox,
        "receive_smss": get_receivesms_me_inbox,
    }
    func = providers.get(provider)
    return func(sid) if func else None

# ============== Flask + Threading ==============
@app.route('/')
@app.route('/health')
def health_check():
    return "Bot is running!", 200

def run_bot():
    print("🤖 বট চলছে...")
    bot.infinity_polling()

if __name__ == "__main__":
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.daemon = True
    bot_thread.start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)