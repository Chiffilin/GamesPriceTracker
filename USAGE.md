# 🎮 Automatic Game Parsing from Steam

## 🚀 How It Works

When adding a game to watchlist by **Steam App ID**, the system automatically:

1. ✅ Checks the database - if game with this `external_id` exists
2. ✅ If NOT - parses information from Steam API
3. ✅ Creates game in database with current price and discount
4. ✅ Adds to user's watchlist

## 📝 Usage

### API Request

**Endpoint:** `POST /api/v1/watchlist`

**Body:**
```json
{
  "steam_app_id": "730"
}
```

**Example (CS:GO):**
```bash
curl -X POST "http://localhost:8000/api/v1/watchlist" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"steam_app_id": "730"}'
```

**Example (Cyberpunk 2077):**
```bash
curl -X POST "http://localhost:8000/api/v1/watchlist" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"steam_app_id": "1091500"}'
```

### Response

```json
{
  "id": 1,
  "game": {
    "id": 1,
    "title": "Counter-Strike: Global Offensive",
    "external_id": "730",
    "last_discount_percent": 0,
    "last_price": 0.0,
    "currency": "USD"
  },
  "created_at": "2024-01-15T10:30:00"
}
```

## 🔍 How to Find Steam App ID

### Method 1: From Game URL
```
https://store.steampowered.com/app/730/CounterStrike_Global_Offensive/
                                    ^^^
                                App ID = 730
```

### Method 2: Via SteamDB
1. Open https://steamdb.info/
2. Find the game
3. App ID in URL: `https://steamdb.info/app/730/`

### Popular Games:
- CS:GO: `730`
- Dota 2: `570`
- Cyberpunk 2077: `1091500`
- Elden Ring: `1245620`
- GTA V: `271590`

## ⚡ What Happens Inside

```python
# 1. Check database
game = db.query(Game).filter(Game.external_id == "730").first()

# 2. If not found - parse
if not game:
    parsed = steam_parser.parse_single("730")
    game = Game(
        title=parsed.title,
        external_id=parsed.external_id,
        last_price=parsed.price,
        currency=parsed.currency,
        last_discount_percent=parsed.discount_percent
    )
    db.add(game)

# 3. Add to watchlist
watchlist_item = Watchlist(user_id=user.id, game_id=game.id)
db.add(watchlist_item)
```

## 🛡️ Protection

- ✅ **Rate Limiting**: 1.5 sec between Steam requests
- ✅ **Duplicates**: Check before adding
- ✅ **Validation**: Verify game exists in Steam
- ✅ **Transactions**: Rollback on errors

## ❌ Possible Errors

### 1. Game Not Found in Steam
```json
{
  "detail": "Failed to parse game 999999 from Steam"
}
```
**Solution:** Check App ID correctness

### 2. Game Already in Watchlist
```json
{
  "detail": "Game already in watchlist"
}
```
**Solution:** Game already added, no action needed

### 3. Unauthorized
```json
{
  "detail": "Not authenticated"
}
```
**Solution:** Add token to header `Authorization: Bearer YOUR_TOKEN`

## 🎯 Advantages

1. **Convenience**: No need to manually create games
2. **Relevance**: Prices parsed from Steam in real-time
3. **Automation**: One request = game in DB + watchlist
4. **Security**: Rate limiting protects from ban

## 📊 Swagger UI

Documentation available at:
```
http://localhost:8000/docs
```

You can test the API directly in your browser!

## 🔄 Price Updates

After adding game to watchlist:
- ✅ Prices update **every 6 hours** automatically
- ✅ Notification sent on discount increase
- ✅ Price history saved in database
