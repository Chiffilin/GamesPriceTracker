# 📱 Telegram Notifications Setup

Guide to configure personal Telegram notifications for price alerts.

## 🤖 Step 1: Create Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Follow instructions:
   - Choose bot name (e.g., "GamesPriceTracker Bot")
   - Choose username (e.g., "gamespricetracker_bot")
4. Copy the **bot token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

## 💬 Step 2: Get Your Chat ID

1. Search for your bot in Telegram
2. Send `/start` to your bot
3. Open in browser: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
4. Find `"chat":{"id":123456789}` - this is your chat ID

**Or use helper script:**
```bash
python get_chat_id.py YOUR_BOT_TOKEN
```

## ⚙️ Step 3: Configure Bot Token

Add bot token to `.env` file:

```env
APP_TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

Or in `docker-compose.yml`:

```yaml
environment:
  - APP_TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

## 🔗 Step 4: Bind Your Chat ID

Each user must bind their Telegram chat ID to receive notifications:

```bash
# Login first
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -d "username=user@example.com&password=password123"

# Bind Telegram chat ID
curl -X POST "http://localhost:8000/api/v1/user/telegram/bind?chat_id=YOUR_CHAT_ID" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 🧪 Step 5: Test

Add a game to watchlist. When price changes, you'll receive a personal Telegram notification!

## 📝 Message Format

Notifications look like:

```
🎮 Price Alert!

Counter-Strike: Global Offensive now has 50% discount!
New price: 299.00 UAH
```

## 🔧 API Endpoints

### Bind Telegram
```bash
POST /api/v1/user/telegram/bind?chat_id=YOUR_CHAT_ID
```

### Unbind Telegram
```bash
DELETE /api/v1/user/telegram/unbind
```

## 🔧 Troubleshooting

### Bot not sending messages
- Check bot token is correct in `.env`
- Ensure you sent `/start` to the bot
- Verify chat ID is bound to your account

### "Forbidden: bot was blocked by the user"
- Unblock the bot in Telegram
- Send `/start` again
- Re-bind chat ID

### Not receiving notifications
- Check if you have games in watchlist
- Verify telegram_chat_id is set: check `/api/v1/user/telegram/bind`
- Wait for price check (every 12 hours)

## 🔒 Security

- Never commit `.env` file with real tokens
- Keep bot token secret
- Each user has their own chat ID
- Notifications sent only to users with games in watchlist
