# API Examples

Примеры использования API GamesPriceTracker.

## 🔐 Аутентификация

### Регистрация
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

### Вход
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=securepassword123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

## 🎮 Watchlist

### Добавить игру (автопарсинг из Steam)
```bash
curl -X POST "http://localhost:8000/api/v1/watchlist" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"steam_app_id": "730"}'
```

### Получить мой watchlist
```bash
curl -X GET "http://localhost:8000/api/v1/watchlist" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Удалить игру из watchlist
```bash
curl -X DELETE "http://localhost:8000/api/v1/watchlist/1" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 🎯 Игры

### Список всех игр
```bash
curl -X GET "http://localhost:8000/api/v1/games?skip=0&limit=10"
```

### Информация об игре (по внутреннему ID)
```bash
curl -X GET "http://localhost:8000/api/v1/games/1"
```

### Информация об игре (по Steam App ID)
```bash
curl -X GET "http://localhost:8000/api/v1/games/730"
```

### История цен игры
```bash
curl -X GET "http://localhost:8000/api/v1/games/730/prices?limit=20"
```

## 💰 Цены

### История цен с фильтрами
```bash
curl -X GET "http://localhost:8000/api/v1/prices?game_id=1&limit=50"
```

## 📊 Популярные Steam App ID

- **CS:GO**: 730
- **Dota 2**: 570
- **Cyberpunk 2077**: 1091500
- **Elden Ring**: 1245620
- **GTA V**: 271590
- **Red Dead Redemption 2**: 1174180
- **The Witcher 3**: 292030

## 🔍 Swagger UI

Интерактивная документация доступна по адресу:
```
http://localhost:8000/docs
```
