# Error Codes Reference

All API errors follow a standardized format with error codes.

## Response Format

```json
{
  "detail": "Human-readable error message",
  "error_code": "DOMAIN_ERROR_TYPE"
}
```

## Error Code Format

`DOMAIN_ERROR_TYPE`

- **DOMAIN**: Module/feature (AUTH, USER, GAME, WATCHLIST, PRICE)
- **ERROR_TYPE**: Descriptive error name (UPPERCASE_UNDERSCORE)

## Error Codes

### Authentication (AUTH_*)

| Code | Status | Description |
|------|--------|-------------|
| `AUTH_INVALID_CREDENTIALS` | 401 | Invalid email or password |
| `AUTH_USER_EXISTS` | 409 | User already exists |

### User (USER_*)

| Code | Status | Description |
|------|--------|-------------|
| `USER_NOT_AUTHORIZED` | 401 | User not authorized |
| `USER_NOT_FOUND` | 404 | User not found |

### Game (GAME_*)

| Code | Status | Description |
|------|--------|-------------|
| `GAME_ALREADY_EXISTS` | 409 | Game already exists |
| `GAME_NOT_FOUND` | 404 | Game not found |

### Watchlist (WATCHLIST_*)

| Code | Status | Description |
|------|--------|-------------|
| `WATCHLIST_ALREADY_EXISTS` | 409 | Item already in watchlist |
| `WATCHLIST_NOT_FOUND` | 404 | Watchlist item not found |

### Price (PRICE_*)

| Code | Status | Description |
|------|--------|-------------|
| `PRICE_SERVICE_ERROR` | 500 | General price service error |
| `PRICE_CREATE_FAILED` | 400 | Failed to create price |
| `PRICE_READ_FAILED` | 500 | Failed to read prices |
| `PRICE_UPDATE_FAILED` | 400 | Failed to update price |
| `PRICE_DELETE_FAILED` | 400 | Failed to delete price |
| `PRICE_NOT_FOUND` | 404 | Price not found |

### System (INTERNAL_*)

| Code | Status | Description |
|------|--------|-------------|
| `INTERNAL_ERROR` | 500 | Internal server error |
| `BUSINESS_ERROR` | 400 | Generic business error |

## Examples

### Invalid Credentials

```bash
POST /api/v1/auth/login
```

Response (401):
```json
{
  "detail": "Invalid email or password",
  "error_code": "AUTH_INVALID_CREDENTIALS"
}
```

### User Already Exists

```bash
POST /api/v1/auth/register
```

Response (409):
```json
{
  "detail": "User already exists",
  "error_code": "AUTH_USER_EXISTS"
}
```

### Game Not Found

```bash
GET /api/v1/games/999999
```

Response (404):
```json
{
  "detail": "Game not found: id=999999",
  "error_code": "GAME_NOT_FOUND"
}
```

### Watchlist Item Already Exists

```bash
POST /api/v1/watchlist
```

Response (409):
```json
{
  "detail": "Watchlist item already exists: id=1",
  "error_code": "WATCHLIST_ALREADY_EXISTS"
}
```

## Client Implementation

### JavaScript/TypeScript

```typescript
try {
  const response = await fetch('/api/v1/auth/login', {
    method: 'POST',
    body: JSON.stringify({ email, password })
  });

  if (!response.ok) {
    const error = await response.json();

    switch (error.error_code) {
      case 'AUTH_INVALID_CREDENTIALS':
        showError('Invalid email or password');
        break;
      case 'USER_NOT_FOUND':
        showError('User not found');
        break;
      default:
        showError(error.detail);
    }
  }
} catch (error) {
  console.error('Request failed:', error);
}
```

### Python

```python
import requests

response = requests.post('/api/v1/auth/login', json={
    'email': email,
    'password': password
})

if not response.ok:
    error = response.json()
    error_code = error.get('error_code')

    if error_code == 'AUTH_INVALID_CREDENTIALS':
        print('Invalid credentials')
    elif error_code == 'USER_NOT_FOUND':
        print('User not found')
    else:
        print(error.get('detail'))
```

## Adding New Error Codes

1. Create exception class in appropriate file:

```python
# src/app/core/exceptions/your_domain.py
from app.core.exceptions.base import BusinessError

class YourError(BusinessError):
    status_code = 400
    error_code = "DOMAIN_ERROR_TYPE"
    detail = "Error description"
```

2. Update this documentation
3. Use in your code:

```python
from app.core.exceptions.your_domain import YourError

raise YourError()
```
