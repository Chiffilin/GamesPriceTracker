# 📱 Telegram Notifications Setup

Guide to configure Telegram notifications for price alerts.

## 🤖 Step 1: Create Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Follow instructions:
   - Choose bot name (e.g., "GamesPriceTracker Bot")
   - Choose username (e.g., "gamespricetracker_bot")
4. Copy the **bot token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

## 💬 Step 2: Get Chat ID

### Option 1: Personal notifications
1. Search for your bot in Telegram
2. Send `/start` to your bot
3. Open in browser: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
4. Find `"chat":{"id":123456789}` - this is your chat ID

### Option 2: Group notifications
1. Create a Telegram group
2. Add your bot to the group
3. Send a message in the group
4. Open: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
5. Find `"chat":{"id":-123456789}` - this is your group chat ID (negative number)

## ⚙️ Step 3: Configure Application

Add to `.env` file:

```env
APP_TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
APP_TELEGRAM_CHAT_ID=123456789
```

Or in `docker-compose.yml`:

```yaml
environment:
  - APP_TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
  - APP_TELEGRAM_CHAT_ID=123456789
```

## 🧪 Step 4: Test

Restart the application and add a game to watchlist. When price changes, you'll receive a Telegram notification!

## 📝 Message Format

Notifications look like:

```
🎮 Price Alert!

Counter-Strike: Global Offensive now has 50% discount!
New price: 299.00 UAH
```

## 🔧 Troubleshooting

### Bot not sending messages
- Check bot token is correct
- Ensure you sent `/start` to the bot
- Verify chat ID is correct

### "Forbidden: bot was blocked by the user"
- Unblock the bot in Telegram
- Send `/start` again

### "Chat not found"
- Double-check chat ID
- For groups, make sure bot is still a member

## 🔒 Security

- Never commit `.env` file with real tokens
- Keep bot token secret
- Use environment variables in production
