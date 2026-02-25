# 🎮 GamesPriceTracker

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Steam game price tracking system with discount notifications.

## 🚀 Features

- **Automatic game parsing** - add games by Steam App ID, the system fetches information automatically
- Steam game price monitoring
- Personal watchlist for each user
- Automatic notifications on discount increases
- REST API for management
- JWT authentication

## 🛠 Technologies

- **FastAPI** - web framework
- **SQLAlchemy 2.0** - ORM
- **SQLite** - database
- **APScheduler** - background tasks
- **Pydantic** - data validation

## 🚀 Quick Start with Docker

```bash
# Clone and run
git clone https://github.com/chiffilin/GamesPriceTracker.git
cd GamesPriceTracker
docker-compose up -d

# Check status
curl http://localhost:8000/health
```

✅ API running at: http://localhost:8000
📚 Documentation: http://localhost:8000/docs

## 📦 Installation

### Using Docker (Recommended)

```bash
# Clone repository
git clone https://github.com/chiffilin/GamesPriceTracker.git
cd GamesPriceTracker

# Start with Docker Compose
docker-compose up -d
```

### Manual Installation

```bash
# Clone repository
git clone https://github.com/chiffilin/GamesPriceTracker.git
cd GamesPriceTracker

# Install dependencies (using uv)
uv sync

# Or with pip
pip install -e .
```

## ⚙️ Configuration

Create `.env` file:

```env
# Application
APP_DATABASE_URL=sqlite:///./data/prices.db
APP_DEBUG=false

# Security (generate with: openssl rand -hex 32)
APP_SECRET_KEY=your-secret-key-here
APP_ALGORITHM=HS256
APP_ACCESS_TOKEN_EXPIRE_MINUTES=30

# Telegram (optional)
APP_TELEGRAM_BOT_TOKEN=your-bot-token-here
```

## 📱 Telegram Notifications

1. Create bot via [@BotFather](https://t.me/botfather)
2. Get your chat ID: send `/start` to bot, then visit:
   ```
   https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
   ```
3. Add bot token to `.env`
4. Bind your chat ID via API:
   ```bash
   curl -X POST "http://localhost:8000/api/v1/user/telegram/bind?chat_id=YOUR_CHAT_ID" \
     -H "Authorization: Bearer YOUR_TOKEN"
   ```

## 🏃 Running

```bash
# Start server
python run.py

# Or via uvicorn
uvicorn app.main:app --reload
```

API will be available at: http://localhost:8000

API Documentation: http://localhost:8000/docs

## 📚 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - registration
- `POST /api/v1/auth/login` - login

### Watchlist (main functionality)
- `POST /api/v1/watchlist` - add game by Steam App ID (auto-parsing)
- `GET /api/v1/watchlist` - my watchlist
- `DELETE /api/v1/watchlist/{game_id}` - remove from watchlist

### Games (read-only)
- `GET /api/v1/games` - list all games (with pagination)
- `GET /api/v1/games/{id}` - game information (accepts internal ID or Steam App ID)
- `GET /api/v1/games/{id}/prices` - price history (accepts internal ID or Steam App ID)

### Prices (read-only)
- `GET /api/v1/prices` - price history with filters

## 🎮 Quick Start

### Add game to watchlist

```bash
# 1. Register
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'

# 2. Login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -d "username=user@example.com&password=password123"

# 3. Add CS:GO to watchlist (automatically parses from Steam)
curl -X POST "http://localhost:8000/api/v1/watchlist" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"steam_app_id": "730"}'
```

**Popular Steam App IDs:**
- CS:GO: `730`
- Dota 2: `570`
- Cyberpunk 2077: `1091500`
- Elden Ring: `1245620`

**Documentation:**
- 🤝 [How to contribute](docs/CONTRIBUTING.md)
- 📝 [Changelog](docs/CHANGELOG.md)
- ⚠️ [Error codes reference](docs/ERROR_CODES.md)

## 🏗 Architecture

```
src/app/
├── api/              # API endpoints
├── core/             # Configuration, DB, security
├── domain/           # Domain models and DTOs
├── infrastructure/   # Parsers, notifications
├── models/           # SQLAlchemy models
├── repositories/     # Database operations
├── schemas/          # Pydantic schemas
└── services/         # Business logic
```

## 🔧 Development

```bash
# Linting
ruff check .
ruff format .

# Type checking
mypy .

# Pre-commit hooks
pre-commit install
pre-commit run --all-files
```

## 🤝 Contributing

All improvements are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md)

## 📝 Roadmap

- [x] Docker containerization
- [x] Telegram notifications
- [ ] Support for other stores (Epic Games, GOG)
- [ ] Target price setting
- [ ] Email notifications
- [ ] Steam request caching
- [ ] Extended testing

## 📄 License

MIT
