"""
Neroxa Tasks Bot
================
Install: pip install pyTelegramBotAPI
Run:     python bot.py
"""

import telebot
from telebot import types
import json
import os
import time
import datetime
from functools import wraps

# â”€â”€â”€ CONFIG â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
BOT_TOKEN = "8691371811:AAHAQUI_FuUnZcKmxiEbsCAlaZjz9pYyBCQ"
ADMIN_ID   = 8502686983

REQUIRED_CHANNELS = [
    {"name": "NeroxaOfficial", "link": "https://t.me/NeroxaOfficial",  "username": "@NeroxaOfficial"},
    {"name": "NeroxaUpdate",   "link": "https://t.me/NeroxaUpdate",    "username": "@NeroxaUpdate"},
]

DB_FILE = "db.json"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# â”€â”€â”€ TRANSLATIONS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
TEXTS = {
    "en": {
        "welcome": "ðŸ‘‹ <b>Welcome to Neroxa Tasks!</b>\n\nðŸ’° Complete tasks and earn coins!\n\nðŸ“Œ How it works:\n1. Go to Tasks\n2. Complete the task\n3. Submit Proof inside the same task\n4. Send screenshot\n5. Admin approves â†’ you get coins!",
        "main_menu": "ðŸ  <b>Main Menu</b>\nChoose an option:",
        "tasks": "ðŸ“‹ Tasks",
        "balance": "ðŸ’° Balance",
        "referral": "ðŸ‘¥ Referral",
        "withdraw": "ðŸ’³ Withdraw",
        "news": "ðŸ“¢ News",
        "rules": "â„¹ï¸ Rules",
        "join_first": "âš ï¸ Please join our channels first:\n\n{channels}\n\nThen press âœ… Check Join",
        "check_join": "âœ… Check Join",
        "not_joined": "âŒ You haven't joined all channels yet!",
        "no_tasks": "ðŸ“‹ No tasks available right now.",
        "task_detail": "ðŸ“‹ <b>{name}</b>\n\nðŸ“ {desc}\n\nðŸ’° Reward: <b>{reward} coins</b>",
        "start_task": "ðŸš€ Start Task",
        "submit_proof": "ðŸ“¤ Submit Proof",
        "proof_prompt": "ðŸ“¸ Send your screenshot as proof for task: <b>{name}</b>",
        "proof_received": "âœ… Your proof has been submitted!\nStatus: â³ Pending review",
        "already_submitted": "âš ï¸ You already submitted proof for this task!",
        "balance_msg": "ðŸ’° <b>Your Balance</b>\n\nCoins: <b>{coins}</b>",
        "referral_msg": "ðŸ‘¥ <b>Referral Program</b>\n\nðŸ”— Your link: {link}\n\nðŸ‘« Total referrals: {count}\nðŸ’° Reward per referral: {reward} coins",
        "withdraw_prompt": "ðŸ’³ <b>Withdraw</b>\n\nMinimum: {min} coins\nYour balance: {bal} coins\n\nSend your withdraw request (amount & payment info):",
        "withdraw_low": "âŒ Minimum withdraw is {min} coins. You have {bal} coins.",
        "withdraw_sent": "âœ… Withdraw request submitted! Admin will review soon.",
        "no_news": "ðŸ“¢ No news yet.",
        "rules_text": "ðŸ“œ <b>Rules</b>\n\nâŒ Fake screenshot = BAN\nâŒ Multiple accounts = BAN\nâŒ Spam = BAN\n\nâœ… Be honest and fair!",
        "banned": "ðŸš« You are banned from this bot.",
        "approved": "âœ… Your submission for <b>{task}</b> has been approved!\nðŸ’° +{coins} coins added!",
        "rejected": "âŒ Your submission for <b>{task}</b> was rejected.\nReason: {reason}",
        "back": "â¬…ï¸ Back",
        "language_select": "ðŸŒ Select Language:",
    },
    "bn": {
        "welcome": "ðŸ‘‹ <b>Neroxa Tasks à¦ à¦¸à§à¦¬à¦¾à¦—à¦¤à¦®!</b>\n\nðŸ’° à¦•à¦¾à¦œ à¦•à¦°à§‡ coin à¦†à¦¯à¦¼ à¦•à¦°à§à¦¨!\n\nðŸ“Œ à¦•à¦¿à¦­à¦¾à¦¬à§‡ à¦•à¦¾à¦œ à¦•à¦°à¦¬à§‡à¦¨:\n1. Tasks à¦ à¦¯à¦¾à¦¨\n2. Task complete à¦•à¦°à§à¦¨\n3. à¦à¦•à¦‡ task à¦ Submit Proof à¦¦à¦¿à¦¨\n4. Screenshot à¦¦à¦¿à¦¨\n5. Admin approve à¦•à¦°à¦²à§‡ coin à¦ªà¦¾à¦¬à§‡à¦¨!",
        "main_menu": "ðŸ  <b>à¦®à§‡à¦‡à¦¨ à¦®à§‡à¦¨à§</b>\nà¦…à¦ªà¦¶à¦¨ à¦¬à§‡à¦›à§‡ à¦¨à¦¿à¦¨:",
        "tasks": "ðŸ“‹ à¦Ÿà¦¾à¦¸à§à¦•",
        "balance": "ðŸ’° à¦¬à§à¦¯à¦¾à¦²à§‡à¦¨à§à¦¸",
        "referral": "ðŸ‘¥ à¦°à§‡à¦«à¦¾à¦°à§‡à¦²",
        "withdraw": "ðŸ’³ à¦‰à¦‡à¦¥à¦¡à§à¦°",
        "news": "ðŸ“¢ à¦¨à¦¿à¦‰à¦œ",
        "rules": "â„¹ï¸ à¦¨à¦¿à¦¯à¦¼à¦®",
        "join_first": "âš ï¸ à¦ªà§à¦°à¦¥à¦®à§‡ à¦šà§à¦¯à¦¾à¦¨à§‡à¦²à§‡ à¦œà¦¯à¦¼à§‡à¦¨ à¦•à¦°à§à¦¨:\n\n{channels}\n\nà¦¤à¦¾à¦°à¦ªà¦° âœ… à¦šà§‡à¦• à¦•à¦°à§à¦¨",
        "check_join": "âœ… à¦šà§‡à¦• à¦•à¦°à§à¦¨",
        "not_joined": "âŒ à¦†à¦ªà¦¨à¦¿ à¦à¦–à¦¨à§‹ à¦¸à¦¬ à¦šà§à¦¯à¦¾à¦¨à§‡à¦²à§‡ à¦œà¦¯à¦¼à§‡à¦¨ à¦•à¦°à§‡à¦¨à¦¨à¦¿!",
        "no_tasks": "ðŸ“‹ à¦à¦–à¦¨ à¦•à§‹à¦¨à§‹ à¦Ÿà¦¾à¦¸à§à¦• à¦¨à§‡à¦‡à¥¤",
        "task_detail": "ðŸ“‹ <b>{name}</b>\n\nðŸ“ {desc}\n\nðŸ’° à¦ªà§à¦°à¦¸à§à¦•à¦¾à¦°: <b>{reward} à¦•à¦¯à¦¼à§‡à¦¨</b>",
        "start_task": "ðŸš€ à¦Ÿà¦¾à¦¸à§à¦• à¦¶à§à¦°à§ à¦•à¦°à§à¦¨",
        "submit_proof": "ðŸ“¤ à¦ªà§à¦°à¦®à¦¾à¦£ à¦¦à¦¿à¦¨",
        "proof_prompt": "ðŸ“¸ à¦Ÿà¦¾à¦¸à§à¦•à§‡à¦° à¦œà¦¨à§à¦¯ à¦¸à§à¦•à§à¦°à¦¿à¦¨à¦¶à¦Ÿ à¦¦à¦¿à¦¨: <b>{name}</b>",
        "proof_received": "âœ… à¦†à¦ªà¦¨à¦¾à¦° à¦ªà§à¦°à¦®à¦¾à¦£ à¦œà¦®à¦¾ à¦¹à¦¯à¦¼à§‡à¦›à§‡!\nà¦¸à§à¦Ÿà§à¦¯à¦¾à¦Ÿà¦¾à¦¸: â³ à¦ªà§‡à¦¨à§à¦¡à¦¿à¦‚",
        "already_submitted": "âš ï¸ à¦†à¦ªà¦¨à¦¿ à¦à¦‡ à¦Ÿà¦¾à¦¸à§à¦•à§‡à¦° à¦œà¦¨à§à¦¯ à¦‡à¦¤à¦¿à¦®à¦§à§à¦¯à§‡ à¦œà¦®à¦¾ à¦¦à¦¿à¦¯à¦¼à§‡à¦›à§‡à¦¨!",
        "balance_msg": "ðŸ’° <b>à¦†à¦ªà¦¨à¦¾à¦° à¦¬à§à¦¯à¦¾à¦²à§‡à¦¨à§à¦¸</b>\n\nà¦•à¦¯à¦¼à§‡à¦¨: <b>{coins}</b>",
        "referral_msg": "ðŸ‘¥ <b>à¦°à§‡à¦«à¦¾à¦°à§‡à¦² à¦ªà§à¦°à§‹à¦—à§à¦°à¦¾à¦®</b>\n\nðŸ”— à¦†à¦ªà¦¨à¦¾à¦° à¦²à¦¿à¦™à§à¦•: {link}\n\nðŸ‘« à¦®à§‹à¦Ÿ à¦°à§‡à¦«à¦¾à¦°à§‡à¦²: {count}\nðŸ’° à¦ªà§à¦°à¦¤à¦¿ à¦°à§‡à¦«à¦¾à¦°à§‡à¦²à§‡: {reward} à¦•à¦¯à¦¼à§‡à¦¨",
        "withdraw_prompt": "ðŸ’³ <b>à¦‰à¦‡à¦¥à¦¡à§à¦°</b>\n\nà¦®à¦¿à¦¨à¦¿à¦®à¦¾à¦®: {min} à¦•à¦¯à¦¼à§‡à¦¨\nà¦†à¦ªà¦¨à¦¾à¦° à¦¬à§à¦¯à¦¾à¦²à§‡à¦¨à§à¦¸: {bal} à¦•à¦¯à¦¼à§‡à¦¨\n\nà¦‰à¦‡à¦¥à¦¡à§à¦° à¦°à¦¿à¦•à§‹à¦¯à¦¼à§‡à¦¸à§à¦Ÿ à¦ªà¦¾à¦ à¦¾à¦¨:",
        "withdraw_low": "âŒ à¦®à¦¿à¦¨à¦¿à¦®à¦¾à¦® à¦‰à¦‡à¦¥à¦¡à§à¦° {min} à¦•à¦¯à¦¼à§‡à¦¨à¥¤ à¦†à¦ªà¦¨à¦¾à¦° à¦†à¦›à§‡ {bal} à¦•à¦¯à¦¼à§‡à¦¨à¥¤",
        "withdraw_sent": "âœ… à¦‰à¦‡à¦¥à¦¡à§à¦° à¦°à¦¿à¦•à§‹à¦¯à¦¼à§‡à¦¸à§à¦Ÿ à¦œà¦®à¦¾ à¦¹à¦¯à¦¼à§‡à¦›à§‡! à¦à¦¡à¦®à¦¿à¦¨ à¦¶à§€à¦˜à§à¦°à¦‡ à¦¦à§‡à¦–à¦¬à§‡à¥¤",
        "no_news": "ðŸ“¢ à¦à¦–à¦¨à§‹ à¦•à§‹à¦¨à§‹ à¦¨à¦¿à¦‰à¦œ à¦¨à§‡à¦‡à¥¤",
        "rules_text": "ðŸ“œ <b>à¦¨à¦¿à¦¯à¦¼à¦®</b>\n\nâŒ à¦¨à¦•à¦² à¦¸à§à¦•à§à¦°à¦¿à¦¨à¦¶à¦Ÿ = BAN\nâŒ à¦à¦•à¦¾à¦§à¦¿à¦• à¦…à§à¦¯à¦¾à¦•à¦¾à¦‰à¦¨à§à¦Ÿ = BAN\nâŒ à¦¸à§à¦ªà§à¦¯à¦¾à¦® = BAN\n\nâœ… à¦¸à§Ž à¦¥à¦¾à¦•à§à¦¨!",
        "banned": "ðŸš« à¦†à¦ªà¦¨à¦¿ à¦à¦‡ à¦¬à¦Ÿ à¦¥à§‡à¦•à§‡ à¦¬à§à¦¯à¦¾à¦¨ à¦¹à¦¯à¦¼à§‡à¦›à§‡à¦¨à¥¤",
        "approved": "âœ… <b>{task}</b> à¦à¦° à¦¸à¦¾à¦¬à¦®à¦¿à¦¶à¦¨ à¦…à§à¦¯à¦¾à¦ªà§à¦°à§à¦­ à¦¹à¦¯à¦¼à§‡à¦›à§‡!\nðŸ’° +{coins} à¦•à¦¯à¦¼à§‡à¦¨ à¦¯à§‹à¦— à¦¹à¦¯à¦¼à§‡à¦›à§‡!",
        "rejected": "âŒ <b>{task}</b> à¦à¦° à¦¸à¦¾à¦¬à¦®à¦¿à¦¶à¦¨ à¦°à¦¿à¦œà§‡à¦•à§à¦Ÿ à¦¹à¦¯à¦¼à§‡à¦›à§‡à¥¤\nà¦•à¦¾à¦°à¦£: {reason}",
        "back": "â¬…ï¸ à¦ªà§‡à¦›à¦¨à§‡",
        "language_select": "ðŸŒ à¦­à¦¾à¦·à¦¾ à¦¬à§‡à¦›à§‡ à¦¨à¦¿à¦¨:",
    },
    "hi": {
        "welcome": "ðŸ‘‹ <b>Neroxa Tasks à¤®à¥‡à¤‚ à¤†à¤ªà¤•à¤¾ à¤¸à¥à¤µà¤¾à¤—à¤¤ à¤¹à¥ˆ!</b>\n\nðŸ’° à¤•à¤¾à¤°à¥à¤¯ à¤•à¤°à¥‡à¤‚ à¤”à¤° à¤¸à¤¿à¤•à¥à¤•à¥‡ à¤•à¤®à¤¾à¤à¤‚!\n\nðŸ“Œ à¤•à¥ˆà¤¸à¥‡ à¤•à¤¾à¤® à¤•à¤°à¥‡à¤‚:\n1. Tasks à¤ªà¤° à¤œà¤¾à¤à¤‚\n2. Task à¤ªà¥‚à¤°à¤¾ à¤•à¤°à¥‡à¤‚\n3. Submit Proof à¤­à¥‡à¤œà¥‡à¤‚\n4. Screenshot à¤­à¥‡à¤œà¥‡à¤‚\n5. Admin approve à¤•à¤°à¥‡ â†’ coins à¤®à¤¿à¤²à¥‡à¤‚à¤—à¥‡!",
        "main_menu": "ðŸ  <b>à¤®à¥à¤–à¥à¤¯ à¤®à¥‡à¤¨à¥‚</b>\nà¤µà¤¿à¤•à¤²à¥à¤ª à¤šà¥à¤¨à¥‡à¤‚:",
        "tasks": "ðŸ“‹ à¤Ÿà¤¾à¤¸à¥à¤•",
        "balance": "ðŸ’° à¤¬à¥ˆà¤²à¥‡à¤‚à¤¸",
        "referral": "ðŸ‘¥ à¤°à¥‡à¤«à¤°à¤²",
        "withdraw": "ðŸ’³ à¤¨à¤¿à¤•à¤¾à¤¸à¥€",
        "news": "ðŸ“¢ à¤¸à¤®à¤¾à¤šà¤¾à¤°",
        "rules": "â„¹ï¸ à¤¨à¤¿à¤¯à¤®",
        "join_first": "âš ï¸ à¤ªà¤¹à¤²à¥‡ à¤šà¥ˆà¤¨à¤² à¤œà¥‰à¤‡à¤¨ à¤•à¤°à¥‡à¤‚:\n\n{channels}\n\nà¤«à¤¿à¤° âœ… Check Join à¤¦à¤¬à¤¾à¤à¤‚",
        "check_join": "âœ… Check Join",
        "not_joined": "âŒ à¤†à¤ªà¤¨à¥‡ à¤…à¤­à¥€ à¤¸à¤­à¥€ à¤šà¥ˆà¤¨à¤² à¤œà¥‰à¤‡à¤¨ à¤¨à¤¹à¥€à¤‚ à¤•à¤¿à¤!",
        "no_tasks": "ðŸ“‹ à¤…à¤­à¥€ à¤•à¥‹à¤ˆ à¤Ÿà¤¾à¤¸à¥à¤• à¤¨à¤¹à¥€à¤‚ à¤¹à¥ˆà¥¤",
        "task_detail": "ðŸ“‹ <b>{name}</b>\n\nðŸ“ {desc}\n\nðŸ’° à¤ªà¥à¤°à¤¸à¥à¤•à¤¾à¤°: <b>{reward} coins</b>",
        "start_task": "ðŸš€ Task à¤¶à¥à¤°à¥‚ à¤•à¤°à¥‡à¤‚",
        "submit_proof": "ðŸ“¤ Proof à¤­à¥‡à¤œà¥‡à¤‚",
        "proof_prompt": "ðŸ“¸ Task à¤•à¤¾ screenshot à¤­à¥‡à¤œà¥‡à¤‚: <b>{name}</b>",
        "proof_received": "âœ… Proof à¤œà¤®à¤¾ à¤¹à¥‹ à¤—à¤¯à¤¾!\nà¤¸à¥à¤¥à¤¿à¤¤à¤¿: â³ Pending",
        "already_submitted": "âš ï¸ à¤†à¤ªà¤¨à¥‡ à¤‡à¤¸ task à¤•à¥‡ à¤²à¤¿à¤ à¤ªà¤¹à¤²à¥‡ à¤¹à¥€ à¤œà¤®à¤¾ à¤•à¤° à¤¦à¤¿à¤¯à¤¾ à¤¹à¥ˆ!",
        "balance_msg": "ðŸ’° <b>à¤†à¤ªà¤•à¤¾ à¤¬à¥ˆà¤²à¥‡à¤‚à¤¸</b>\n\nCoins: <b>{coins}</b>",
        "referral_msg": "ðŸ‘¥ <b>à¤°à¥‡à¤«à¤°à¤² à¤ªà¥à¤°à¥‹à¤—à¥à¤°à¤¾à¤®</b>\n\nðŸ”— à¤†à¤ªà¤•à¤¾ à¤²à¤¿à¤‚à¤•: {link}\n\nðŸ‘« à¤•à¥à¤² à¤°à¥‡à¤«à¤°à¤²: {count}\nðŸ’° à¤ªà¥à¤°à¤¤à¤¿ à¤°à¥‡à¤«à¤°à¤²: {reward} coins",
        "withdraw_prompt": "ðŸ’³ <b>à¤¨à¤¿à¤•à¤¾à¤¸à¥€</b>\n\nà¤¨à¥à¤¯à¥‚à¤¨à¤¤à¤®: {min} coins\nà¤†à¤ªà¤•à¤¾ à¤¬à¥ˆà¤²à¥‡à¤‚à¤¸: {bal} coins\n\nà¤¨à¤¿à¤•à¤¾à¤¸à¥€ à¤…à¤¨à¥à¤°à¥‹à¤§ à¤­à¥‡à¤œà¥‡à¤‚:",
        "withdraw_low": "âŒ à¤¨à¥à¤¯à¥‚à¤¨à¤¤à¤® {min} coins à¤šà¤¾à¤¹à¤¿à¤à¥¤ à¤†à¤ªà¤•à¥‡ à¤ªà¤¾à¤¸ {bal} coins à¤¹à¥ˆà¤‚à¥¤",
        "withdraw_sent": "âœ… à¤¨à¤¿à¤•à¤¾à¤¸à¥€ à¤…à¤¨à¥à¤°à¥‹à¤§ à¤­à¥‡à¤œà¤¾ à¤—à¤¯à¤¾! Admin à¤œà¤²à¥à¤¦ à¤¦à¥‡à¤–à¥‡à¤—à¤¾à¥¤",
        "no_news": "ðŸ“¢ à¤…à¤­à¥€ à¤•à¥‹à¤ˆ à¤¸à¤®à¤¾à¤šà¤¾à¤° à¤¨à¤¹à¥€à¤‚à¥¤",
        "rules_text": "ðŸ“œ <b>à¤¨à¤¿à¤¯à¤®</b>\n\nâŒ à¤¨à¤•à¤²à¥€ screenshot = BAN\nâŒ à¤•à¤ˆ account = BAN\nâŒ Spam = BAN",
        "banned": "ðŸš« à¤†à¤ª à¤‡à¤¸ à¤¬à¥‰à¤Ÿ à¤¸à¥‡ ban à¤¹à¥ˆà¤‚à¥¤",
        "approved": "âœ… <b>{task}</b> approved!\nðŸ’° +{coins} coins à¤œà¥‹à¤¡à¤¼à¥‡ à¤—à¤!",
        "rejected": "âŒ <b>{task}</b> rejected.\nà¤•à¤¾à¤°à¤£: {reason}",
        "back": "â¬…ï¸ à¤µà¤¾à¤ªà¤¸",
        "language_select": "ðŸŒ à¤­à¤¾à¤·à¤¾ à¤šà¥à¤¨à¥‡à¤‚:",
    },
    "ur": {
        "welcome": "ðŸ‘‹ <b>Neroxa Tasks Ù…ÛŒÚº Ø®ÙˆØ´ Ø¢Ù…Ø¯ÛŒØ¯!</b>\n\nðŸ’° Ú©Ø§Ù… Ú©Ø±ÛŒÚº Ø§ÙˆØ± Ø³Ú©Û’ Ú©Ù…Ø§Ø¦ÛŒÚº!\n\nðŸ“Œ Ú©ÛŒØ³Û’ Ú©Ø±ÛŒÚº:\n1. Tasks Ù¾Ø± Ø¬Ø§Ø¦ÛŒÚº\n2. Task Ù…Ú©Ù…Ù„ Ú©Ø±ÛŒÚº\n3. Proof Ø¬Ù…Ø¹ Ú©Ø±ÛŒÚº\n4. Screenshot Ø¨Ú¾ÛŒØ¬ÛŒÚº\n5. Admin Ù…Ù†Ø¸ÙˆØ±ÛŒ Ø¯Û’ â†’ coins Ù…Ù„ÛŒÚº Ú¯Û’!",
        "main_menu": "ðŸ  <b>Ù…ÛŒÙ† Ù…ÛŒÙ†Ùˆ</b>\nØ¢Ù¾Ø´Ù† Ú†Ù†ÛŒÚº:",
        "tasks": "ðŸ“‹ Ù¹Ø§Ø³Ú©",
        "balance": "ðŸ’° Ø¨ÛŒÙ„Ù†Ø³",
        "referral": "ðŸ‘¥ Ø±ÛŒÙØ±Ù„",
        "withdraw": "ðŸ’³ Ù†Ú©Ø§Ø³ÛŒ",
        "news": "ðŸ“¢ Ø®Ø¨Ø±ÛŒÚº",
        "rules": "â„¹ï¸ Ø§ØµÙˆÙ„",
        "join_first": "âš ï¸ Ù¾ÛÙ„Û’ Ú†ÛŒÙ†Ù„ Ø¬ÙˆØ§Ø¦Ù† Ú©Ø±ÛŒÚº:\n\n{channels}\n\nÙ¾Ú¾Ø± âœ… Check Join Ø¯Ø¨Ø§Ø¦ÛŒÚº",
        "check_join": "âœ… Check Join",
        "not_joined": "âŒ Ø¢Ù¾ Ù†Û’ Ø§Ø¨Ú¾ÛŒ ØªÙ…Ø§Ù… Ú†ÛŒÙ†Ù„ Ø¬ÙˆØ§Ø¦Ù† Ù†ÛÛŒÚº Ú©ÛŒÛ’!",
        "no_tasks": "ðŸ“‹ Ø§Ø¨Ú¾ÛŒ Ú©ÙˆØ¦ÛŒ Ù¹Ø§Ø³Ú© Ù†ÛÛŒÚºÛ”",
        "task_detail": "ðŸ“‹ <b>{name}</b>\n\nðŸ“ {desc}\n\nðŸ’° Ø§Ù†Ø¹Ø§Ù…: <b>{reward} coins</b>",
        "start_task": "ðŸš€ Ù¹Ø§Ø³Ú© Ø´Ø±ÙˆØ¹ Ú©Ø±ÛŒÚº",
        "submit_proof": "ðŸ“¤ Proof Ø¬Ù…Ø¹ Ú©Ø±ÛŒÚº",
        "proof_prompt": "ðŸ“¸ Ù¹Ø§Ø³Ú© Ú©Ø§ screenshot Ø¨Ú¾ÛŒØ¬ÛŒÚº: <b>{name}</b>",
        "proof_received": "âœ… Proof Ø¬Ù…Ø¹ ÛÙˆ Ú¯ÛŒØ§!\nØ­Ø§Ù„Øª: â³ Ø²ÛŒØ± Ø¬Ø§Ø¦Ø²Û",
        "already_submitted": "âš ï¸ Ø¢Ù¾ Ù†Û’ Ù¾ÛÙ„Û’ ÛÛŒ Ø§Ø³ Ù¹Ø§Ø³Ú© Ú©Ø§ proof Ø¬Ù…Ø¹ Ú©Ø± Ø¯ÛŒØ§ ÛÛ’!",
        "balance_msg": "ðŸ’° <b>Ø¢Ù¾ Ú©Ø§ Ø¨ÛŒÙ„Ù†Ø³</b>\n\nCoins: <b>{coins}</b>",
        "referral_msg": "ðŸ‘¥ <b>Ø±ÛŒÙØ±Ù„ Ù¾Ø±ÙˆÚ¯Ø±Ø§Ù…</b>\n\nðŸ”— Ø¢Ù¾ Ú©Ø§ Ù„Ù†Ú©: {link}\n\nðŸ‘« Ú©Ù„ Ø±ÛŒÙØ±Ù„Ø²: {count}\nðŸ’° ÙÛŒ Ø±ÛŒÙØ±Ù„: {reward} coins",
        "withdraw_prompt": "ðŸ’³ <b>Ù†Ú©Ø§Ø³ÛŒ</b>\n\nÚ©Ù… Ø§Ø² Ú©Ù…: {min} coins\nØ¢Ù¾ Ú©Ø§ Ø¨ÛŒÙ„Ù†Ø³: {bal} coins\n\nÙ†Ú©Ø§Ø³ÛŒ Ú©ÛŒ Ø¯Ø±Ø®ÙˆØ§Ø³Øª Ø¨Ú¾ÛŒØ¬ÛŒÚº:",
        "withdraw_low": "âŒ Ú©Ù… Ø§Ø² Ú©Ù… {min} coins Ú†Ø§ÛÛŒØ¦ÚºÛ” Ø¢Ù¾ Ú©Û’ Ù¾Ø§Ø³ {bal} coins ÛÛŒÚºÛ”",
        "withdraw_sent": "âœ… Ù†Ú©Ø§Ø³ÛŒ Ú©ÛŒ Ø¯Ø±Ø®ÙˆØ§Ø³Øª Ø¬Ù…Ø¹! Admin Ø¬Ù„Ø¯ Ø¯ÛŒÚ©Ú¾Û’ Ú¯Ø§Û”",
        "no_news": "ðŸ“¢ Ø§Ø¨Ú¾ÛŒ Ú©ÙˆØ¦ÛŒ Ø®Ø¨Ø± Ù†ÛÛŒÚºÛ”",
        "rules_text": "ðŸ“œ <b>Ø§ØµÙˆÙ„</b>\n\nâŒ Ø¬Ø¹Ù„ÛŒ screenshot = BAN\nâŒ Ú©Ø¦ÛŒ accounts = BAN\nâŒ Spam = BAN",
        "banned": "ðŸš« Ø¢Ù¾ Ø§Ø³ Ø¨ÙˆÙ¹ Ø³Û’ ban ÛÛŒÚºÛ”",
        "approved": "âœ… <b>{task}</b> Ù…Ù†Ø¸ÙˆØ± ÛÙˆ Ú¯ÛŒØ§!\nðŸ’° +{coins} coins Ø´Ø§Ù…Ù„!",
        "rejected": "âŒ <b>{task}</b> Ù…Ø³ØªØ±Ø¯ ÛÙˆØ§Û”\nÙˆØ¬Û: {reason}",
        "back": "â¬…ï¸ ÙˆØ§Ù¾Ø³",
        "language_select": "ðŸŒ Ø²Ø¨Ø§Ù† Ù…Ù†ØªØ®Ø¨ Ú©Ø±ÛŒÚº:",
    },
}

def t(uid, key, **kwargs):
    lang = get_user_lang(uid)
    text = TEXTS.get(lang, TEXTS["en"]).get(key, TEXTS["en"].get(key, key))
    return text.format(**kwargs) if kwargs else text

# â”€â”€â”€ DATABASE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
DEFAULT_DB = {
    "users": {},
    "tasks": {},
    "submissions": {},
    "news": [],
    "buttons": [],
    "settings": {
        "referral_reward": 10,
        "min_withdraw": 100,
        "coin_rate": 1,
        "rules": "",
        "payment_method": "bKash / Nagad",
        "bot_name": "Neroxa Tasks Bot",
    },
    "task_counter": 0,
    "submission_counter": 0,
    "withdraw_requests": [],
}

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return json.loads(json.dumps(DEFAULT_DB))

def save_db(db):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

def get_db():
    return load_db()

# â”€â”€â”€ USER HELPERS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def ensure_user(uid, username=None, first_name=None, ref=None):
    db = get_db()
    uid = str(uid)
    if uid not in db["users"]:
        db["users"][uid] = {
            "id": uid,
            "username": username or "",
            "name": first_name or "User",
            "coins": 0,
            "lang": "en",
            "referrals": [],
            "referred_by": None,
            "banned": False,
            "joined": str(datetime.datetime.now()),
        }
        # Handle referral
        if ref and str(ref) != uid and str(ref) in db["users"]:
            db["users"][uid]["referred_by"] = str(ref)
            ref_reward = db["settings"].get("referral_reward", 10)
            db["users"][str(ref)]["coins"] += ref_reward
            db["users"][str(ref)]["referrals"].append(uid)
            try:
                bot.send_message(int(ref), f"ðŸŽ‰ New referral! +{ref_reward} coins added!")
            except:
                pass
        save_db(db)
    return db["users"][uid]

def get_user_lang(uid):
    db = get_db()
    uid = str(uid)
    if uid in db["users"]:
        return db["users"][uid].get("lang", "en")
    return "en"

def is_banned(uid):
    db = get_db()
    uid = str(uid)
    return db["users"].get(uid, {}).get("banned", False)

def is_admin(uid):
    return int(uid) == ADMIN_ID

# â”€â”€â”€ CHANNEL CHECK â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def check_channels(uid):
    for ch in REQUIRED_CHANNELS:
        try:
            member = bot.get_chat_member(ch["username"], uid)
            if member.status in ["left", "kicked"]:
                return False
        except:
            return False
    return True

def send_join_prompt(message):
    uid = message.from_user.id
    channels_text = "\n".join([f"â€¢ <a href='{c['link']}'>{c['name']}</a>" for c in REQUIRED_CHANNELS])
    markup = types.InlineKeyboardMarkup()
    for c in REQUIRED_CHANNELS:
        markup.add(types.InlineKeyboardButton(f"ðŸ“¢ {c['name']}", url=c["link"]))
    markup.add(types.InlineKeyboardButton(t(uid, "check_join"), callback_data="check_join"))
    bot.send_message(uid, t(uid, "join_first", channels=channels_text), reply_markup=markup)

# â”€â”€â”€ MAIN MENU â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def send_main_menu(uid, chat_id=None):
    if chat_id is None:
        chat_id = uid
    db = get_db()
    uid_str = str(uid)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    lang = get_user_lang(uid)
    markup.add(
        types.KeyboardButton(TEXTS[lang]["tasks"]),
        types.KeyboardButton(TEXTS[lang]["balance"]),
        types.KeyboardButton(TEXTS[lang]["referral"]),
        types.KeyboardButton(TEXTS[lang]["withdraw"]),
        types.KeyboardButton(TEXTS[lang]["news"]),
        types.KeyboardButton(TEXTS[lang]["rules"]),
        types.KeyboardButton("ðŸŒ Language"),
    )
    # Add custom buttons
    for btn in db.get("buttons", []):
        markup.add(types.KeyboardButton(btn["name"]))

    bot.send_message(chat_id, t(uid, "main_menu"), reply_markup=markup)

# â”€â”€â”€ /start â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@bot.message_handler(commands=["start"])
def cmd_start(message):
    uid = message.from_user.id
    args = message.text.split()
    ref = args[1] if len(args) > 1 else None
    ensure_user(uid, message.from_user.username, message.from_user.first_name, ref)

    if is_banned(uid):
        bot.send_message(uid, t(uid, "banned"))
        return

    if not check_channels(uid):
        send_join_prompt(message)
        return

    bot.send_message(uid, t(uid, "welcome"))
    send_main_menu(uid)

# â”€â”€â”€ /admin â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@bot.message_handler(commands=["admin"])
def cmd_admin(message):
    uid = message.from_user.id
    if not is_admin(uid):
        bot.send_message(uid, "âŒ Access Denied.")
        return
    send_admin_menu(uid)

def send_admin_menu(uid):
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        ("ðŸ“Š Dashboard", "adm_dashboard"),
        ("ðŸ‘¥ Users", "adm_users"),
        ("ðŸ“‹ Tasks", "adm_tasks"),
        ("ðŸ“¤ Submissions", "adm_submissions"),
        ("ðŸ’° Coin Control", "adm_coins"),
        ("ðŸ’³ Withdrawals", "adm_withdrawals"),
        ("ðŸ“¢ News", "adm_news"),
        ("ðŸ”˜ Buttons", "adm_buttons"),
        ("âš™ï¸ Settings", "adm_settings"),
        ("ðŸš« Ban System", "adm_ban"),
    ]
    for text, data in buttons:
        markup.add(types.InlineKeyboardButton(text, callback_data=data))
    bot.send_message(uid, "ðŸ”´ <b>Admin Panel</b>\nWelcome, Admin!", reply_markup=markup)

# â”€â”€â”€ CALLBACK HANDLER â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
user_states = {}  # uid -> state dict

@bot.callback_query_handler(func=lambda c: True)
def handle_callback(call):
    uid = call.from_user.id
    data = call.data

    # â”€â”€ Channel join check â”€â”€
    if data == "check_join":
        if check_channels(uid):
            bot.answer_callback_query(call.id, "âœ… Verified!")
            bot.delete_message(uid, call.message.message_id)
            bot.send_message(uid, t(uid, "welcome"))
            send_main_menu(uid)
        else:
            bot.answer_callback_query(call.id, t(uid, "not_joined"), show_alert=True)
        return

    # â”€â”€ Language select â”€â”€
    if data.startswith("lang_"):
        lang = data.split("_")[1]
        db = get_db()
        db["users"][str(uid)]["lang"] = lang
        save_db(db)
        bot.answer_callback_query(call.id, "âœ…")
        bot.delete_message(uid, call.message.message_id)
        send_main_menu(uid)
        return

    # â”€â”€ Task open â”€â”€
    if data.startswith("task_open_"):
        task_id = data.split("task_open_")[1]
        show_task(uid, task_id, call.message.message_id)
        return

    if data.startswith("task_start_"):
        task_id = data.split("task_start_")[1]
        db = get_db()
        task = db["tasks"].get(task_id)
        if task:
            bot.answer_callback_query(call.id, "Opening task...")
            bot.send_message(uid, f"ðŸ”— Open this link to complete the task:\n{task['link']}")
        return

    if data.startswith("task_submit_"):
        task_id = data.split("task_submit_")[1]
        db = get_db()
        uid_str = str(uid)
        # Check duplicate
        for sid, sub in db["submissions"].items():
            if sub["user_id"] == uid_str and sub["task_id"] == task_id and sub["status"] != "rejected":
                bot.answer_callback_query(call.id, t(uid, "already_submitted"), show_alert=True)
                return
        user_states[uid] = {"state": "awaiting_proof", "task_id": task_id}
        bot.answer_callback_query(call.id)
        task = db["tasks"].get(task_id, {})
        bot.send_message(uid, t(uid, "proof_prompt", name=task.get("name", "")))
        return

    # â”€â”€ Admin callbacks â”€â”€
    if not is_admin(uid):
        bot.answer_callback_query(call.id, "âŒ No access")
        return

    if data == "adm_dashboard":
        show_admin_dashboard(uid, call.message.message_id)
    elif data == "adm_users":
        show_admin_users(uid, call.message.message_id)
    elif data == "adm_tasks":
        show_admin_tasks(uid, call.message.message_id)
    elif data == "adm_add_task":
        user_states[uid] = {"state": "add_task_name"}
        bot.edit_message_text("ðŸ“‹ <b>Add Task</b>\n\nStep 1: Enter task <b>Name</b>:", uid, call.message.message_id)
    elif data == "adm_submissions":
        show_admin_submissions(uid, call.message.message_id)
    elif data.startswith("adm_sub_"):
        parts = data.split("_")
        action = parts[2]  # approve / reject / custom
        sid = parts[3]
        handle_submission_action(uid, call, action, sid)
    elif data == "adm_coins":
        show_coin_control(uid, call.message.message_id)
    elif data.startswith("adm_addcoin_") or data.startswith("adm_remcoin_"):
        action = "add" if "addcoin" in data else "remove"
        user_states[uid] = {"state": f"coin_{action}_select_user"}
        bot.edit_message_text(f"ðŸ’° Enter User ID to {'add' if action=='add' else 'remove'} coins:", uid, call.message.message_id)
    elif data == "adm_withdrawals":
        show_admin_withdrawals(uid, call.message.message_id)
    elif data.startswith("adm_wd_"):
        parts = data.split("_")
        action = parts[2]
        wid = int(parts[3])
        handle_withdrawal_action(uid, call, action, wid)
    elif data == "adm_news":
        show_admin_news(uid, call.message.message_id)
    elif data == "adm_add_news":
        user_states[uid] = {"state": "add_news"}
        bot.edit_message_text("ðŸ“¢ Enter news message to broadcast:", uid, call.message.message_id)
    elif data.startswith("adm_del_news_"):
        idx = int(data.split("adm_del_news_")[1])
        db = get_db()
        if 0 <= idx < len(db["news"]):
            db["news"].pop(idx)
            save_db(db)
        bot.answer_callback_query(call.id, "Deleted!")
        show_admin_news(uid, call.message.message_id)
    elif data == "adm_buttons":
        show_admin_buttons(uid, call.message.message_id)
    elif data == "adm_add_button":
        user_states[uid] = {"state": "add_btn_name"}
        bot.edit_message_text("ðŸ”˜ <b>Add Button</b>\n\nStep 1: Enter button <b>Name</b>:", uid, call.message.message_id)
    elif data.startswith("adm_del_btn_"):
        idx = int(data.split("adm_del_btn_")[1])
        db = get_db()
        if 0 <= idx < len(db["buttons"]):
            db["buttons"].pop(idx)
            save_db(db)
        bot.answer_callback_query(call.id, "Deleted!")
        show_admin_buttons(uid, call.message.message_id)
    elif data.startswith("adm_btntype_"):
        btn_type = data.split("adm_btntype_")[1]
        if uid in user_states:
            user_states[uid]["btn_type"] = btn_type
            user_states[uid]["state"] = "add_btn_value"
        bot.edit_message_text(f"ðŸ”˜ Button type: <b>{btn_type}</b>\n\nStep 3: Enter value:", uid, call.message.message_id)
    elif data == "adm_settings":
        show_admin_settings(uid, call.message.message_id)
    elif data.startswith("adm_set_"):
        key = data.split("adm_set_")[1]
        user_states[uid] = {"state": f"setting_{key}"}
        bot.edit_message_text(f"âš™ï¸ Enter new value for <b>{key}</b>:", uid, call.message.message_id)
    elif data == "adm_ban":
        user_states[uid] = {"state": "ban_select"}
        bot.edit_message_text("ðŸš« Enter User ID to ban/unban:", uid, call.message.message_id)
    elif data.startswith("adm_bantoggle_"):
        target_uid = data.split("adm_bantoggle_")[1]
        db = get_db()
        if target_uid in db["users"]:
            current = db["users"][target_uid].get("banned", False)
            db["users"][target_uid]["banned"] = not current
            save_db(db)
            status = "BANNED" if not current else "UNBANNED"
            bot.answer_callback_query(call.id, f"User {status}!")
            bot.edit_message_text(f"ðŸš« User {target_uid} is now <b>{status}</b>.", uid, call.message.message_id)
    elif data.startswith("adm_del_task_"):
        task_id = data.split("adm_del_task_")[1]
        db = get_db()
        if task_id in db["tasks"]:
            del db["tasks"][task_id]
            save_db(db)
        bot.answer_callback_query(call.id, "Task deleted!")
        show_admin_tasks(uid, call.message.message_id)
    elif data == "adm_back":
        send_admin_menu(uid)
        try:
            bot.delete_message(uid, call.message.message_id)
        except:
            pass

    bot.answer_callback_query(call.id)

# â”€â”€â”€ SHOW TASK â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def show_task(uid, task_id, msg_id=None):
    db = get_db()
    task = db["tasks"].get(task_id)
    if not task:
        bot.send_message(uid, "Task not found.")
        return
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(t(uid, "start_task"), url=task["link"]),
        types.InlineKeyboardButton(t(uid, "submit_proof"), callback_data=f"task_submit_{task_id}"),
    )
    text = t(uid, "task_detail", name=task["name"], desc=task["description"], reward=task["reward"])
    if msg_id:
        try:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
            return
        except:
            pass
    bot.send_message(uid, text, reply_markup=markup)

# â”€â”€â”€ ADMIN PANELS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def show_admin_dashboard(uid, msg_id=None):
    db = get_db()
    total_users = len(db["users"])
    total_tasks = len(db["tasks"])
    pending_subs = sum(1 for s in db["submissions"].values() if s["status"] == "pending")
    pending_wd = sum(1 for w in db["withdraw_requests"] if w["status"] == "pending")
    text = (
        f"ðŸ“Š <b>Dashboard</b>\n\n"
        f"ðŸ‘¥ Users: {total_users}\n"
        f"ðŸ“‹ Tasks: {total_tasks}\n"
        f"ðŸ“¤ Pending Submissions: {pending_subs}\n"
        f"ðŸ’³ Pending Withdrawals: {pending_wd}\n"
    )
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    if msg_id:
        bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
    else:
        bot.send_message(uid, text, reply_markup=markup)

def show_admin_users(uid, msg_id=None):
    db = get_db()
    users = db["users"]
    text = f"ðŸ‘¥ <b>Users</b> (Total: {len(users)})\n\n"
    for u in list(users.values())[:20]:
        status = "ðŸš«" if u.get("banned") else "âœ…"
        text += f"{status} {u['name']} | ID: {u['id']} | ðŸ’° {u['coins']}\n"
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    if msg_id:
        bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
    else:
        bot.send_message(uid, text, reply_markup=markup)

def show_admin_tasks(uid, msg_id=None):
    db = get_db()
    tasks = db["tasks"]
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton("âž• Add Task", callback_data="adm_add_task"))
    for tid, task in tasks.items():
        markup.add(
            types.InlineKeyboardButton(f"ðŸ“‹ {task['name']} | ðŸ’°{task['reward']}", callback_data=f"task_open_{tid}"),
            types.InlineKeyboardButton(f"âŒ Delete {task['name']}", callback_data=f"adm_del_task_{tid}"),
        )
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    text = f"ðŸ“‹ <b>Tasks</b> (Total: {len(tasks)})"
    if msg_id:
        try:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
            return
        except:
            pass
    bot.send_message(uid, text, reply_markup=markup)

def show_admin_submissions(uid, msg_id=None):
    db = get_db()
    pending = [(sid, s) for sid, s in db["submissions"].items() if s["status"] == "pending"]
    if not pending:
        text = "ðŸ“¤ <b>Submissions</b>\n\nNo pending submissions."
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
        if msg_id:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
        else:
            bot.send_message(uid, text, reply_markup=markup)
        return

    for sid, sub in pending[:10]:
        task = db["tasks"].get(sub["task_id"], {})
        user = db["users"].get(sub["user_id"], {})
        text = (
            f"ðŸ“¤ <b>Submission #{sid}</b>\n\n"
            f"ðŸ‘¤ User: {user.get('name', '?')} (ID: {sub['user_id']})\n"
            f"ðŸ“‹ Task: {task.get('name', '?')}\n"
            f"ðŸ’° Reward: {task.get('reward', 0)} coins\n"
        )
        markup = types.InlineKeyboardMarkup(row_width=3)
        markup.add(
            types.InlineKeyboardButton("âœ… Approve", callback_data=f"adm_sub_approve_{sid}"),
            types.InlineKeyboardButton("âŒ Reject", callback_data=f"adm_sub_reject_{sid}"),
            types.InlineKeyboardButton("âœï¸ Custom", callback_data=f"adm_sub_custom_{sid}"),
        )
        # Forward screenshot
        try:
            if sub.get("file_id"):
                bot.send_photo(uid, sub["file_id"], caption=text, reply_markup=markup)
            else:
                bot.send_message(uid, text, reply_markup=markup)
        except:
            bot.send_message(uid, text, reply_markup=markup)

def handle_submission_action(uid, call, action, sid):
    db = get_db()
    sub = db["submissions"].get(sid)
    if not sub:
        bot.answer_callback_query(call.id, "Submission not found!")
        return
    task = db["tasks"].get(sub["task_id"], {})
    user_id = sub["user_id"]

    if action == "approve":
        reward = task.get("reward", 0)
        db["submissions"][sid]["status"] = "approved"
        db["users"][user_id]["coins"] += reward
        save_db(db)
        bot.answer_callback_query(call.id, f"âœ… Approved! +{reward} coins")
        try:
            bot.send_message(int(user_id), t(user_id, "approved", task=task.get("name","?"), coins=reward))
        except:
            pass
        try:
            bot.delete_message(uid, call.message.message_id)
        except:
            pass

    elif action == "reject":
        user_states[uid] = {"state": "reject_reason", "sid": sid, "user_id": user_id, "task_name": task.get("name","?")}
        bot.answer_callback_query(call.id)
        bot.send_message(uid, "âœï¸ Enter reject reason:")

    elif action == "custom":
        user_states[uid] = {"state": "custom_reply", "sid": sid, "user_id": user_id}
        bot.answer_callback_query(call.id)
        bot.send_message(uid, "âœï¸ Enter custom message to send user:")

def show_coin_control(uid, msg_id=None):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("âž• Add Coin", callback_data="adm_addcoin_"),
        types.InlineKeyboardButton("âž– Remove Coin", callback_data="adm_remcoin_"),
        types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"),
    )
    text = "ðŸ’° <b>Coin Control</b>"
    if msg_id:
        bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
    else:
        bot.send_message(uid, text, reply_markup=markup)

def show_admin_withdrawals(uid, msg_id=None):
    db = get_db()
    pending = [(i, w) for i, w in enumerate(db["withdraw_requests"]) if w["status"] == "pending"]
    if not pending:
        text = "ðŸ’³ <b>Withdrawals</b>\n\nNo pending withdrawals."
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
        if msg_id:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
        else:
            bot.send_message(uid, text, reply_markup=markup)
        return

    for i, wd in pending[:10]:
        user = db["users"].get(wd["user_id"], {})
        text = (
            f"ðŸ’³ <b>Withdrawal #{i}</b>\n\n"
            f"ðŸ‘¤ {user.get('name','?')} (ID: {wd['user_id']})\n"
            f"ðŸ’° Amount: {wd['amount']} coins\n"
            f"ðŸ“ Info: {wd['info']}\n"
        )
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("âœ… Approve", callback_data=f"adm_wd_approve_{i}"),
            types.InlineKeyboardButton("âŒ Reject", callback_data=f"adm_wd_reject_{i}"),
        )
        if msg_id:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
            msg_id = None
        else:
            bot.send_message(uid, text, reply_markup=markup)

def handle_withdrawal_action(uid, call, action, wid):
    db = get_db()
    if wid >= len(db["withdraw_requests"]):
        bot.answer_callback_query(call.id, "Not found!")
        return
    wd = db["withdraw_requests"][wid]
    user_id = wd["user_id"]

    if action == "approve":
        db["withdraw_requests"][wid]["status"] = "approved"
        save_db(db)
        bot.answer_callback_query(call.id, "âœ… Approved!")
        try:
            bot.send_message(int(user_id), "âœ… Your withdrawal has been approved!")
        except:
            pass
    elif action == "reject":
        db["withdraw_requests"][wid]["status"] = "rejected"
        # Refund coins
        amount = wd.get("amount", 0)
        db["users"][user_id]["coins"] += amount
        save_db(db)
        bot.answer_callback_query(call.id, "âŒ Rejected & refunded!")
        try:
            bot.send_message(int(user_id), f"âŒ Your withdrawal was rejected. {amount} coins refunded.")
        except:
            pass
    try:
        bot.delete_message(uid, call.message.message_id)
    except:
        pass

def show_admin_news(uid, msg_id=None):
    db = get_db()
    news = db.get("news", [])
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton("âž• Add News", callback_data="adm_add_news"))
    for i, n in enumerate(news):
        markup.add(types.InlineKeyboardButton(f"âŒ Delete: {n[:30]}", callback_data=f"adm_del_news_{i}"))
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    text = f"ðŸ“¢ <b>News</b> ({len(news)} items)"
    if msg_id:
        try:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
            return
        except:
            pass
    bot.send_message(uid, text, reply_markup=markup)

def show_admin_buttons(uid, msg_id=None):
    db = get_db()
    buttons = db.get("buttons", [])
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton("âž• Add Button", callback_data="adm_add_button"))
    for i, btn in enumerate(buttons):
        markup.add(types.InlineKeyboardButton(f"âŒ {btn['name']} [{btn['type']}]", callback_data=f"adm_del_btn_{i}"))
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    text = f"ðŸ”˜ <b>Custom Buttons</b> ({len(buttons)})"
    if msg_id:
        try:
            bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
            return
        except:
            pass
    bot.send_message(uid, text, reply_markup=markup)

def show_admin_settings(uid, msg_id=None):
    db = get_db()
    s = db["settings"]
    text = (
        f"âš™ï¸ <b>Settings</b>\n\n"
        f"ðŸŽ Referral Reward: {s['referral_reward']} coins\n"
        f"ðŸ’³ Min Withdraw: {s['min_withdraw']} coins\n"
        f"ðŸ’± Coin Rate: {s['coin_rate']}\n"
        f"ðŸ’³ Payment Method: {s['payment_method']}\n"
        f"ðŸ¤– Bot Name: {s['bot_name']}\n"
    )
    markup = types.InlineKeyboardMarkup(row_width=2)
    settings_list = [
        ("ðŸŽ Referral Reward", "referral_reward"),
        ("ðŸ’³ Min Withdraw", "min_withdraw"),
        ("ðŸ’± Coin Rate", "coin_rate"),
        ("ðŸ’³ Payment Method", "payment_method"),
        ("ðŸ“œ Rules", "rules"),
        ("ðŸ¤– Bot Name", "bot_name"),
    ]
    for label, key in settings_list:
        markup.add(types.InlineKeyboardButton(label, callback_data=f"adm_set_{key}"))
    markup.add(types.InlineKeyboardButton("â¬…ï¸ Back", callback_data="adm_back"))
    if msg_id:
        bot.edit_message_text(text, uid, msg_id, reply_markup=markup)
    else:
        bot.send_message(uid, text, reply_markup=markup)

# â”€â”€â”€ MESSAGE HANDLER (State Machine) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@bot.message_handler(content_types=["text", "photo"])
def handle_message(message):
    uid = message.from_user.id
    text = message.text or ""

    if is_banned(uid):
        bot.send_message(uid, t(uid, "banned"))
        return

    if not check_channels(uid):
        send_join_prompt(message)
        return

    ensure_user(uid, message.from_user.username, message.from_user.first_name)

    lang = get_user_lang(uid)

    # â”€â”€ Proof submission (photo) â”€â”€
    if message.content_type == "photo" and uid in user_states and user_states[uid].get("state") == "awaiting_proof":
        state = user_states.pop(uid)
        task_id = state["task_id"]
        db = get_db()
        file_id = message.photo[-1].file_id
        db["submission_counter"] += 1
        sid = str(db["submission_counter"])
        db["submissions"][sid] = {
            "user_id": str(uid),
            "task_id": task_id,
            "file_id": file_id,
            "status": "pending",
            "timestamp": str(datetime.datetime.now()),
        }
        save_db(db)
        bot.send_message(uid, t(uid, "proof_received"))
        # Notify admin
        task = db["tasks"].get(task_id, {})
        user = db["users"].get(str(uid), {})
        caption = (
            f"ðŸ“¤ <b>New Submission #{sid}</b>\n\n"
            f"ðŸ‘¤ {user.get('name','?')} (ID: {uid})\n"
            f"ðŸ“‹ Task: {task.get('name','?')}\n"
            f"ðŸ’° Reward: {task.get('reward',0)} coins"
        )
        markup = types.InlineKeyboardMarkup(row_width=3)
        markup.add(
            types.InlineKeyboardButton("âœ… Approve", callback_data=f"adm_sub_approve_{sid}"),
            types.InlineKeyboardButton("âŒ Reject", callback_data=f"adm_sub_reject_{sid}"),
            types.InlineKeyboardButton("âœï¸ Custom", callback_data=f"adm_sub_custom_{sid}"),
        )
        try:
            bot.send_photo(ADMIN_ID, file_id, caption=caption, reply_markup=markup)
        except:
            bot.send_message(ADMIN_ID, caption, reply_markup=markup)
        return

    # â”€â”€ State machine for admin inputs â”€â”€
    if uid in user_states:
        state = user_states[uid]
        current = state.get("state", "")

        # Add task steps
        if current == "add_task_name":
            state["name"] = text
            state["state"] = "add_task_desc"
            bot.send_message(uid, "Step 2: Enter task <b>Description</b>:")
            return
        if current == "add_task_desc":
            state["desc"] = text
            state["state"] = "add_task_link"
            bot.send_message(uid, "Step 3: Enter task <b>Link</b>:")
            return
        if current == "add_task_link":
            state["link"] = text
            state["state"] = "add_task_reward"
            bot.send_message(uid, "Step 4: Enter task <b>Reward</b> (coins):")
            return
        if current == "add_task_reward":
            try:
                reward = int(text)
            except:
                bot.send_message(uid, "âŒ Enter a valid number.")
                return
            state["reward"] = reward
            state["state"] = "add_task_confirm"
            bot.send_message(uid,
                f"âœ… Confirm task?\n\n"
                f"Name: {state['name']}\n"
                f"Desc: {state['desc']}\n"
                f"Link: {state['link']}\n"
                f"Reward: {reward} coins\n\n"
                f"Send <b>YES</b> to confirm or <b>NO</b> to cancel."
            )
            return
        if current == "add_task_confirm":
            if text.upper() == "YES":
                db = get_db()
                db["task_counter"] += 1
                tid = str(db["task_counter"])
                db["tasks"][tid] = {
                    "id": tid,
                    "name": state["name"],
                    "description": state["desc"],
                    "link": state["link"],
                    "reward": state["reward"],
                    "created": str(datetime.datetime.now()),
                }
                save_db(db)
                bot.send_message(uid, f"âœ… Task '<b>{state['name']}</b>' added!")
            else:
                bot.send_message(uid, "âŒ Cancelled.")
            user_states.pop(uid, None)
            send_admin_menu(uid)
            return

        # Add button steps
        if current == "add_btn_name":
            state["btn_name"] = text
            state["state"] = "add_btn_type"
            markup = types.InlineKeyboardMarkup(row_width=2)
            for bt in ["message", "link", "reward", "task", "command"]:
                markup.add(types.InlineKeyboardButton(bt, callback_data=f"adm_btntype_{bt}"))
            bot.send_message(uid, "Step 2: Select button <b>Type</b>:", reply_markup=markup)
            return
        if current == "add_btn_value":
            db = get_db()
            db["buttons"].append({
                "name": state["btn_name"],
                "type": state["btn_type"],
                "value": text,
            })
            save_db(db)
            bot.send_message(uid, f"âœ… Button '<b>{state['btn_name']}</b>' added!")
            user_states.pop(uid, None)
            send_admin_menu(uid)
            return

        # Coin control
        if current in ("coin_add_select_user", "coin_remove_select_user"):
            state["target_uid"] = text
            state["state"] = "coin_add_amount" if "add" in current else "coin_remove_amount"
            bot.send_message(uid, "Enter amount of coins:")
            return
        if current in ("coin_add_amount", "coin_remove_amount"):
            try:
                amount = int(text)
            except:
                bot.send_message(uid, "âŒ Invalid number.")
                return
            target_uid = state.get("target_uid")
            db = get_db()
            if target_uid not in db["users"]:
                bot.send_message(uid, "âŒ User not found.")
                user_states.pop(uid, None)
                return
            if "add" in current:
                db["users"][target_uid]["coins"] += amount
                bot.send_message(uid, f"âœ… +{amount} coins added to user {target_uid}")
                try:
                    bot.send_message(int(target_uid), f"ðŸ’° Admin added +{amount} coins to your account!")
                except:
                    pass
            else:
                db["users"][target_uid]["coins"] = max(0, db["users"][target_uid]["coins"] - amount)
                bot.send_message(uid, f"âœ… -{amount} coins removed from user {target_uid}")
            save_db(db)
            user_states.pop(uid, None)
            send_admin_menu(uid)
            return

        # Add news
        if current == "add_news":
            db = get_db()
            db["news"].append(text)
            save_db(db)
            # Broadcast
            count = 0
            for u_id in db["users"]:
                try:
                    bot.send_message(int(u_id), f"ðŸ“¢ <b>News</b>\n\n{text}")
                    count += 1
                except:
                    pass
            bot.send_message(uid, f"âœ… News broadcast to {count} users!")
            user_states.pop(uid, None)
            send_admin_menu(uid)
            return

        # Reject reason
        if current == "reject_reason":
            sid = state["sid"]
            user_id = state["user_id"]
            task_name = state.get("task_name", "?")
            db = get_db()
            db["submissions"][sid]["status"] = "rejected"
            save_db(db)
            try:
                bot.send_message(int(user_id), t(user_id, "rejected", task=task_name, reason=text))
            except:
                pass
            bot.send_message(uid, "âœ… Rejected and user notified.")
            user_states.pop(uid, None)
            return

        # Custom reply
        if current == "custom_reply":
            user_id = state["user_id"]
            try:
                bot.send_message(int(user_id), f"ðŸ“¬ <b>Message from Admin:</b>\n\n{text}")
            except:
                pass
            bot.send_message(uid, "âœ… Message sent to user.")
            user_states.pop(uid, None)
            return

        # Settings
        if current.startswith("setting_"):
            key = current.split("setting_")[1]
            db = get_db()
            try:
                if key in ("referral_reward", "min_withdraw", "coin_rate"):
                    db["settings"][key] = int(text)
                else:
                    db["settings"][key] = text
                save_db(db)
                bot.send_message(uid, f"âœ… Setting '<b>{key}</b>' updated!")
            except:
                bot.send_message(uid, "âŒ Invalid value.")
            user_states.pop(uid, None)
            send_admin_menu(uid)
            return

        # Ban select
        if current == "ban_select":
            target_uid = text.strip()
            db = get_db()
            if target_uid not in db["users"]:
                bot.send_message(uid, "âŒ User not found.")
                user_states.pop(uid, None)
                return
            current_ban = db["users"][target_uid].get("banned", False)
            markup = types.InlineKeyboardMarkup()
            label = "ðŸ”“ Unban" if current_ban else "ðŸš« Ban"
            markup.add(types.InlineKeyboardButton(label, callback_data=f"adm_bantoggle_{target_uid}"))
            u = db["users"][target_uid]
            bot.send_message(uid,
                f"ðŸ‘¤ {u['name']} (ID: {target_uid})\n"
                f"Status: {'ðŸš« Banned' if current_ban else 'âœ… Active'}",
                reply_markup=markup
            )
            user_states.pop(uid, None)
            return

    # â”€â”€ Menu buttons â”€â”€
    texts_all = {
        "tasks": [TEXTS[l]["tasks"] for l in TEXTS],
        "balance": [TEXTS[l]["balance"] for l in TEXTS],
        "referral": [TEXTS[l]["referral"] for l in TEXTS],
        "withdraw": [TEXTS[l]["withdraw"] for l in TEXTS],
        "news": [TEXTS[l]["news"] for l in TEXTS],
        "rules": [TEXTS[l]["rules"] for l in TEXTS],
    }

    if text in texts_all["tasks"]:
        db = get_db()
        tasks = db["tasks"]
        if not tasks:
            bot.send_message(uid, t(uid, "no_tasks"))
            return
        markup = types.InlineKeyboardMarkup(row_width=1)
        for tid, task in tasks.items():
            markup.add(types.InlineKeyboardButton(
                f"ðŸ“‹ {task['name']} | ðŸ’°{task['reward']}",
                callback_data=f"task_open_{tid}"
            ))
        bot.send_message(uid, "ðŸ“‹ <b>Available Tasks</b>", reply_markup=markup)

    elif text in texts_all["balance"]:
        db = get_db()
        coins = db["users"].get(str(uid), {}).get("coins", 0)
        bot.send_message(uid, t(uid, "balance_msg", coins=coins))

    elif text in texts_all["referral"]:
        db = get_db()
        u = db["users"].get(str(uid), {})
        bot_info = bot.get_me()
        link = f"https://t.me/{bot_info.username}?start={uid}"
        ref_count = len(u.get("referrals", []))
        reward = db["settings"].get("referral_reward", 10)
        bot.send_message(uid, t(uid, "referral_msg", link=link, count=ref_count, reward=reward))

    elif text in texts_all["withdraw"]:
        db = get_db()
        u = db["users"].get(str(uid), {})
        bal = u.get("coins", 0)
        min_wd = db["settings"].get("min_withdraw", 100)
        if bal < min_wd:
            bot.send_message(uid, t(uid, "withdraw_low", min=min_wd, bal=bal))
            return
        pm = db["settings"].get("payment_method", "bKash / Nagad")
        bot.send_message(uid, t(uid, "withdraw_prompt", min=min_wd, bal=bal) + f"\n\nðŸ’³ Payment: {pm}")
        user_states[uid] = {"state": "withdraw_info", "bal": bal, "min": min_wd}

    elif text in texts_all["news"]:
        db = get_db()
        news = db.get("news", [])
        if not news:
            bot.send_message(uid, t(uid, "no_news"))
            return
        for n in news[-5:]:
            bot.send_message(uid, f"ðŸ“¢ {n}")

    elif text in texts_all["rules"]:
        db = get_db()
        custom_rules = db["settings"].get("rules", "")
        if custom_rules:
            bot.send_message(uid, f"ðŸ“œ <b>Rules</b>\n\n{custom_rules}")
        else:
            bot.send_message(uid, t(uid, "rules_text"))

    elif text == "ðŸŒ Language":
        markup = types.InlineKeyboardMarkup(row_width=2)
        for code, label in [("en","ðŸ‡¬ðŸ‡§ English"),("bn","ðŸ‡§ðŸ‡© à¦¬à¦¾à¦‚à¦²à¦¾"),("hi","ðŸ‡®ðŸ‡³ à¤¹à¤¿à¤‚à¤¦à¥€"),("ur","ðŸ‡µðŸ‡° Ø§Ø±Ø¯Ùˆ")]:
            markup.add(types.InlineKeyboardButton(label, callback_data=f"lang_{code}"))
        bot.send_message(uid, t(uid, "language_select"), reply_markup=markup)

    else:
        # Check withdraw info state
        if uid in user_states and user_states[uid].get("state") == "withdraw_info":
            db = get_db()
            u = db["users"].get(str(uid), {})
            bal = u.get("coins", 0)
            min_wd = db["settings"].get("min_withdraw", 100)
            # Try to parse amount from start of message
            parts = text.split()
            try:
                amount = int(parts[0])
            except:
                amount = min_wd
            if amount < min_wd or amount > bal:
                bot.send_message(uid, f"âŒ Invalid amount. Min: {min_wd}, Your balance: {bal}")
                return
            db["users"][str(uid)]["coins"] -= amount
            db["withdraw_requests"].append({
                "user_id": str(uid),
                "amount": amount,
                "info": text,
                "status": "pending",
                "timestamp": str(datetime.datetime.now()),
            })
            save_db(db)
            bot.send_message(uid, t(uid, "withdraw_sent"))
            user_states.pop(uid, None)
            # Notify admin
            user = db["users"].get(str(uid), {})
            wid = len(db["withdraw_requests"]) - 1
            markup = types.InlineKeyboardMarkup(row_width=2)
            markup.add(
                types.InlineKeyboardButton("âœ… Approve", callback_data=f"adm_wd_approve_{wid}"),
                types.InlineKeyboardButton("âŒ Reject", callback_data=f"adm_wd_reject_{wid}"),
            )
            try:
                bot.send_message(ADMIN_ID,
                    f"ðŸ’³ <b>New Withdrawal Request</b>\n\n"
                    f"ðŸ‘¤ {user.get('name','?')} (ID: {uid})\n"
                    f"ðŸ’° Amount: {amount} coins\n"
                    f"ðŸ“ Info: {text}",
                    reply_markup=markup
                )
            except:
                pass
            return

        # Check custom buttons
        db = get_db()
        for btn in db.get("buttons", []):
            if btn["name"] == text:
                btype = btn["type"]
                val = btn["value"]
                if btype == "message":
                    bot.send_message(uid, val)
                elif btype == "link":
                    markup = types.InlineKeyboardMarkup()
                    markup.add(types.InlineKeyboardButton("ðŸ”— Open Link", url=val))
                    bot.send_message(uid, "ðŸ”— Click to open:", reply_markup=markup)
                elif btype == "reward":
                    try:
                        coins = int(val)
                        # Cooldown check (simple: store last claim time)
                        last_key = f"btn_last_{btn['name']}"
                        last = db["users"][str(uid)].get(last_key, 0)
                        if time.time() - last < 86400:
                            bot.send_message(uid, "â³ You already claimed this today!")
                            return
                        db["users"][str(uid)]["coins"] += coins
                        db["users"][str(uid)][last_key] = time.time()
                        save_db(db)
                        bot.send_message(uid, f"ðŸ’° +{coins} coins added!")
                    except:
                        bot.send_message(uid, "âŒ Error.")
                elif btype == "task":
                    show_task(uid, val)
                elif btype == "command":
                    bot.send_message(uid, f"âš™ï¸ Running: {val}")
                return

# â”€â”€â”€ RUN â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
if __name__ == "__main__":
    print("ðŸ¤– Neroxa Tasks Bot starting...")
    print(f"Admin ID: {ADMIN_ID}")
    bot.infinity_polling(timeout=30, long_polling_timeout=30)
