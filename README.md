# Flask API Project

A basic Flask application with GET endpoints.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

The app will run on `http://localhost:5000`

## Endpoints

### GET /api/hello
Returns a simple greeting message.

**Response:**
```json
{
  "message": "Hello, World!",
  "status": "success"
}
```

### GET /api/users
Returns a list of users.

**Response:**
```json
{
  "data": [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
    {"id": 3, "name": "Charlie"}
  ],
  "count": 3
}
```

## Testing

You can test the endpoints using curl:

```bash
# Test hello endpoint
curl http://localhost:5000/api/hello

# Test users endpoint
curl http://localhost:5000/api/users
```
