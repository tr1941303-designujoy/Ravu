# 🤖 Temp Service Telegram Bot

একটি শক্তিশালী Telegram বট যা **২০+ ফ্রি API** ব্যবহার করে Temp Mail, Temp Gmail ও Temp Phone Number প্রদান করে। OTP বা ভেরিফিকেশন কোড সরাসরি Telegram-এ রিসিভ করুন।

---

## ✨ ফিচারসমূহ

- 📧 **২০+ Temp Mail / Gmail** প্রোভাইডার (Mail.tm, Temp-Mail.org, 1secmail, Emailnator, GmailNator, Guerrilla Mail সহ)
- 📱 **Temp Phone Number** (Receivesms.me, Quackr.io, Temp-Number.com সহ)
- 🎯 **সার্ভিস সিলেক্টর** – ব্যবহারকারী নিজেই পছন্দের API বেছে নিতে পারবেন
- 📬 **ইনবক্স চেক** – OTP ও মেসেজ সরাসরি বটে দেখুন
- 🧹 **ডেটা ক্লিয়ার** – যেকোনো সময় ডেটা মুছে ফেলুন
- ☁️ **Render ডেপ্লয় রেডি** – Flask হেলথ চেক সহ

---

## 📸 স্ক্রিনশট

> (আপনার বটের স্ক্রিনশট এখানে যোগ করুন)

---

## 🚀 ডেপ্লয়মেন্ট (Render)

### ১. ফাইল তৈরি করুন

| ফাইলের নাম | বিবরণ |
|------------|--------|
| `app.py` | মূল বট কোড |
| `requirements.txt` | Python লাইব্রেরি |
| `README.md` | এই ফাইল |

### ২. Environment Variables (Render)

| Variable | মান |
|----------|-----|
| `BOT_TOKEN` | আপনার Telegram বটের টোকেন (@BotFather থেকে নিন) |

### ৩. Build & Start Command

| Command | Value |
|---------|-------|
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python app.py` |

### ৪. Render-এ ডেপ্লয়

1. GitHub রেপোজিটরিতে কোড পুশ করুন
2. [Render.com](https://render.com) → **New +** → **Web Service**
3. আপনার GitHub রেপো সংযুক্ত করুন
4. উপরের Environment Variables ও Commands সেট করুন
5. **Deploy** বাটনে ক্লিক করুন

### ৫. বট চালু রাখতে (Free Tier)

Render-এর ফ্রি টায়ার ১৫ মিনিট ইনঅ্যাক্টিভ থাকলে স্লিপ হয়। [UptimeRobot](https://uptimerobot.com) ব্যবহার করে প্রতি ৫ মিনিটে আপনার URL-এ হিট করান:
