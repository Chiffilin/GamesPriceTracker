# 🐳 Docker Deployment

Quick guide to run GamesPriceTracker with Docker.

## 🚀 Quick Start

### Using Docker Compose (Recommended)

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

API will be available at: http://localhost:8000

### Using Docker

```bash
# Build image
docker build -t gamespricetracker .

# Run container
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -e APP_SECRET_KEY=your-secret-key \
  --name gamespricetracker \
  gamespricetracker

# View logs
docker logs -f gamespricetracker

# Stop container
docker stop gamespricetracker
```

## ⚙️ Configuration

Set environment variables in `docker-compose.yml` or pass via `-e`:

```yaml
environment:
  - APP_SECRET_KEY=your-secret-key-here
  - APP_DEBUG=false
  - APP_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 📊 Health Check

```bash
curl http://localhost:8000/health
```

## 🔄 Updates

```bash
# Pull latest changes
git pull

# Rebuild and restart
docker-compose up -d --build
```

## 🗄️ Database

Database is stored in `./data/prices.db` (persisted via volume).

## 📝 Useful Commands

```bash
# View running containers
docker-compose ps

# Execute command in container
docker-compose exec app sh

# View logs
docker-compose logs -f app

# Restart service
docker-compose restart app

# Remove everything
docker-compose down -v
```

## 🐛 Troubleshooting

### Port already in use
```bash
# Change port in docker-compose.yml
ports:
  - "8080:8000"  # Use 8080 instead
```

### Permission issues
```bash
# Fix data directory permissions
sudo chown -R $USER:$USER ./data
```

### Database locked
```bash
# Stop container and remove database
docker-compose down
rm -f data/prices.db
docker-compose up -d
```
