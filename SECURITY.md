# 🔒 Security Configuration

Important security settings for production deployment.

## 🔑 Generate Secret Key

**CRITICAL:** Never use default secret key in production!

```bash
# Generate secure secret key
openssl rand -hex 32
```

Add to `.env`:
```env
APP_SECRET_KEY=your-generated-secret-key-here
```

## ⚙️ Security Settings

### Required Settings

```env
# JWT Configuration
APP_SECRET_KEY=71995db69ceb8dc385180056602c3a46e587a0eff41e19d63197b46ec49d75bd
APP_ALGORITHM=HS256
APP_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Optional Settings

```env
# Debug mode (NEVER enable in production)
APP_DEBUG=false

# Telegram Bot Token (keep secret)
APP_TELEGRAM_BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
```

## 🐳 Docker Security

### Environment Variables

Set in `docker-compose.yml`:

```yaml
environment:
  - APP_SECRET_KEY=${APP_SECRET_KEY}
  - APP_TELEGRAM_BOT_TOKEN=${APP_TELEGRAM_BOT_TOKEN}
```

Then create `.env` file in project root:
```env
APP_SECRET_KEY=your-secret-key
APP_TELEGRAM_BOT_TOKEN=your-bot-token
```

### Docker Secrets (Production)

For production, use Docker secrets:

```yaml
secrets:
  app_secret_key:
    external: true
  telegram_bot_token:
    external: true
```

## 🛡️ Best Practices

### 1. Secret Key
- ✅ Use `openssl rand -hex 32` to generate
- ✅ Minimum 32 characters
- ✅ Different for each environment
- ❌ Never commit to git
- ❌ Never share publicly

### 2. Environment Variables
- ✅ Use `.env` file (in `.gitignore`)
- ✅ Use environment-specific files
- ✅ Validate on startup
- ❌ Never hardcode secrets

### 3. JWT Tokens
- ✅ Short expiration time (30 min default)
- ✅ HTTPS only in production
- ✅ Secure cookie flags
- ❌ Never log tokens

### 4. Database
- ✅ Use strong passwords
- ✅ Limit connections
- ✅ Regular backups
- ❌ Never expose publicly

### 5. API
- ✅ Rate limiting
- ✅ Input validation
- ✅ CORS configuration
- ❌ Never expose internal errors

## 🔍 Security Checklist

Before deploying to production:

- [ ] Generated unique SECRET_KEY
- [ ] Set APP_DEBUG=false
- [ ] Configured HTTPS
- [ ] Set up rate limiting
- [ ] Configured CORS
- [ ] Enabled logging
- [ ] Set up monitoring
- [ ] Regular security updates
- [ ] Database backups configured
- [ ] Secrets not in git

## 🚨 If Secret Key Compromised

1. **Immediately** generate new secret key
2. Update `.env` file
3. Restart application
4. All users must re-login
5. Investigate breach
6. Review access logs

## 📚 Additional Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [JWT Best Practices](https://tools.ietf.org/html/rfc8725)
