#!/usr/bin/env python3
"""Helper script to get Telegram chat ID."""
import sys

import httpx

if len(sys.argv) < 2:
    print("Usage: python get_chat_id.py <BOT_TOKEN>")
    print("Example: python get_chat_id.py 123456:ABC-DEF...")
    sys.exit(1)

bot_token = sys.argv[1]
url = f"https://api.telegram.org/bot{bot_token}/getUpdates"

print(f"Fetching updates from: {url}\n")

response = httpx.get(url)
data = response.json()

if not data.get("ok"):
    print("❌ Error:", data.get("description"))
    sys.exit(1)

updates = data.get("result", [])

if not updates:
    print("⚠️  No messages found!")
    print("Please send /start to your bot first, then run this script again.")
    sys.exit(0)

print("✅ Found chat IDs:\n")
for update in updates:
    if "message" in update:
        chat = update["message"]["chat"]
        print(f"Chat ID: {chat['id']}")
        print(f"Type: {chat['type']}")
        if "username" in chat:
            print(f"Username: @{chat['username']}")
        if "first_name" in chat:
            print(f"Name: {chat['first_name']}")
        print("-" * 40)
