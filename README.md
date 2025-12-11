# Warranty Register API

A Flask-based REST API for registering and managing device warranties.

## Setup

### Prerequisites
- Docker and Docker Compose
- Or Python 3.11+ with PostgreSQL

### Using Docker (Recommended)

1. Start the application:
```bash
docker-compose up -d
```

The API will be available at `http://localhost:5001`

### Local Development

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up PostgreSQL and create a database:
```bash
createdb flask_db
```

4. Run the application:
```bash
python app.py
```

## API Endpoints

### Health Check
**GET** `/api/health`

Check if the service is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "Warranty Register API"
}
```

### Register Device for Warranty
**POST** `/api/devices/register`

Register a new device for warranty coverage.

**Request Body:**
```json
{
  "serial_number": "SN123456",
  "product_name": "Laptop Pro",
  "manufacturer": "TechCorp",
  "purchase_date": "2024-01-15",
  "warranty_period_months": 24,
  "owner_name": "John Doe",
  "owner_email": "john@example.com",
  "owner_phone": "555-1234"
}
```

**Response (201 Created):**
```json
{
  "message": "Device registered successfully",
  "status": "success",
  "data": {
    "id": 1,
    "serial_number": "SN123456",
    "product_name": "Laptop Pro",
    "manufacturer": "TechCorp",
    "purchase_date": "2024-01-15",
    "warranty_period_months": 24,
    "owner_name": "John Doe",
    "owner_email": "john@example.com",
    "owner_phone": "555-1234",
    "registration_date": "2025-12-11T12:30:00"
  }
}
```

### Get All Devices
**GET** `/api/devices`

Retrieve all registered devices.

**Response:**
```json
{
  "data": [
    {
      "id": 1,
      "serial_number": "SN123456",
      "product_name": "Laptop Pro",
      "manufacturer": "TechCorp",
      "purchase_date": "2024-01-15",
      "warranty_period_months": 24,
      "owner_name": "John Doe",
      "owner_email": "john@example.com",
      "owner_phone": "555-1234",
      "registration_date": "2025-12-11T12:30:00"
    }
  ],
  "count": 1,
  "status": "success"
}
```

### Get Device by ID
**GET** `/api/devices/<id>`

Retrieve a specific device by its ID.

**Response:**
```json
{
  "data": {
    "id": 1,
    "serial_number": "SN123456",
    "product_name": "Laptop Pro",
    "manufacturer": "TechCorp",
    "purchase_date": "2024-01-15",
    "warranty_period_months": 24,
    "owner_name": "John Doe",
    "owner_email": "john@example.com",
    "owner_phone": "555-1234",
    "registration_date": "2025-12-11T12:30:00"
  },
  "status": "success"
}
```

### Get Device by Serial Number
**GET** `/api/devices/serial/<serial_number>`

Retrieve a device by its serial number.

**Response:** Same as Get Device by ID

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing required field: serial_number",
  "status": "failed"
}
```

### 404 Not Found
```json
{
  "error": "Device not found",
  "status": "failed"
}
```

### 409 Conflict
```json
{
  "error": "Device with this serial number is already registered",
  "status": "failed"
}
```

## Testing

### Using curl

Register a device:
```bash
curl -X POST http://localhost:5001/api/devices/register \
  -H "Content-Type: application/json" \
  -d '{
    "serial_number": "SN123456",
    "product_name": "Laptop Pro",
    "manufacturer": "TechCorp",
    "purchase_date": "2024-01-15",
    "warranty_period_months": 24,
    "owner_name": "John Doe",
    "owner_email": "john@example.com",
    "owner_phone": "555-1234"
  }'
```

Get all devices:
```bash
curl http://localhost:5001/api/devices
```

Get device by ID:
```bash
curl http://localhost:5001/api/devices/1
```

Get device by serial number:
```bash
curl http://localhost:5001/api/devices/serial/SN123456
```

Health check:
```bash
curl http://localhost:5001/api/health
```

## Database Schema

### devices table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| serial_number | VARCHAR(120) | Unique device serial number |
| product_name | VARCHAR(255) | Name of the product |
| manufacturer | VARCHAR(255) | Manufacturer name |
| purchase_date | DATE | Date of purchase |
| warranty_period_months | INTEGER | Warranty duration in months |
| owner_name | VARCHAR(255) | Owner's full name |
| owner_email | VARCHAR(120) | Owner's email address |
| owner_phone | VARCHAR(20) | Owner's phone number (optional) |
| registration_date | DATETIME | When the device was registered |

