from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flasgger import Swagger
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)

# Enable CORS for all routes
CORS(app)

# Setup Swagger/OpenAPI documentation
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "Warranty Register API",
        "description": "API for registering and managing device warranties",
        "version": "1.0.0",
        "contact": {
            "email": "dambakudzai@gmail.com"
        }
    },
    "host": "localhost:5001",
    "basePath": "/api",
    "schemes": ["http", "https"]
})

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'postgresql://postgres:password@db:5432/flask_db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define Device model for Warranty Register
class Device(db.Model):
    __tablename__ = 'devices'
    
    id = db.Column(db.Integer, primary_key=True)
    serial_number = db.Column(db.String(120), unique=True, nullable=False)
    product_name = db.Column(db.String(255), nullable=False)
    manufacturer = db.Column(db.String(255), nullable=False)
    purchase_date = db.Column(db.Date, nullable=False)
    warranty_period_months = db.Column(db.Integer, nullable=False)
    owner_name = db.Column(db.String(255), nullable=False)
    owner_email = db.Column(db.String(120), nullable=False)
    owner_phone = db.Column(db.String(20), nullable=True)
    registration_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'serial_number': self.serial_number,
            'product_name': self.product_name,
            'manufacturer': self.manufacturer,
            'purchase_date': self.purchase_date.isoformat(),
            'warranty_period_months': self.warranty_period_months,
            'owner_name': self.owner_name,
            'owner_email': self.owner_email,
            'owner_phone': self.owner_phone,
            'registration_date': self.registration_date.isoformat()
        }

@app.route('/api/health', methods=['GET'])
def health():
    """
    Health check endpoint
    ---
    tags:
      - System
    responses:
      200:
        description: Service is healthy
        schema:
          properties:
            status:
              type: string
              example: healthy
            service:
              type: string
              example: Warranty Register API
    """
    return {
        'status': 'healthy',
        'service': 'Warranty Register API'
    }, 200

@app.route('/api/devices/register', methods=['POST'])
def register_device():
    """
    Register a new device for warranty
    ---
    tags:
      - Devices
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - serial_number
            - product_name
            - manufacturer
            - purchase_date
            - warranty_period_months
            - owner_name
            - owner_email
          properties:
            serial_number:
              type: string
              example: SN123456
            product_name:
              type: string
              example: Laptop Pro
            manufacturer:
              type: string
              example: TechCorp
            purchase_date:
              type: string
              format: date
              example: "2024-01-15"
            warranty_period_months:
              type: integer
              example: 24
            owner_name:
              type: string
              example: John Doe
            owner_email:
              type: string
              example: john@example.com
            owner_phone:
              type: string
              example: "555-1234"
    responses:
      201:
        description: Device registered successfully
      400:
        description: Missing required field or invalid data
      409:
        description: Device with this serial number already registered
      500:
        description: Server error
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['serial_number', 'product_name', 'manufacturer', 
                          'purchase_date', 'warranty_period_months', 
                          'owner_name', 'owner_email']
        
        for field in required_fields:
            if field not in data or not data[field]:
                return {
                    'error': f'Missing required field: {field}',
                    'status': 'failed'
                }, 400
        
        # Check if serial number already exists
        existing_device = Device.query.filter_by(
            serial_number=data['serial_number']
        ).first()
        
        if existing_device:
            return {
                'error': 'Device with this serial number is already registered',
                'status': 'failed'
            }, 409
        
        # Create new device
        device = Device(
            serial_number=data['serial_number'],
            product_name=data['product_name'],
            manufacturer=data['manufacturer'],
            purchase_date=datetime.strptime(data['purchase_date'], '%Y-%m-%d').date(),
            warranty_period_months=int(data['warranty_period_months']),
            owner_name=data['owner_name'],
            owner_email=data['owner_email'],
            owner_phone=data.get('owner_phone')
        )
        
        db.session.add(device)
        db.session.commit()
        
        return {
            'message': 'Device registered successfully',
            'status': 'success',
            'data': device.to_dict()
        }, 201
        
    except ValueError as e:
        return {
            'error': f'Invalid data format: {str(e)}',
            'status': 'failed'
        }, 400
    except Exception as e:
        db.session.rollback()
        return {
            'error': f'Registration failed: {str(e)}',
            'status': 'failed'
        }, 500

@app.route('/api/devices', methods=['GET'])
def get_all_devices():
    """
    Get all registered devices
    ---
    tags:
      - Devices
    responses:
      200:
        description: List of all registered devices
    """
    devices = Device.query.all()
    return {
        'data': [device.to_dict() for device in devices],
        'count': len(devices),
        'status': 'success'
    }, 200

@app.route('/api/devices/<int:device_id>', methods=['GET'])
def get_device(device_id):
    """
    Get a specific device by ID
    ---
    tags:
      - Devices
    parameters:
      - in: path
        name: device_id
        type: integer
        required: true
    responses:
      200:
        description: Device details
      404:
        description: Device not found
    """
    device = Device.query.get(device_id)
    if not device:
        return {
            'error': 'Device not found',
            'status': 'failed'
        }, 404
    return {
        'data': device.to_dict(),
        'status': 'success'
    }, 200

@app.route('/api/devices/serial/<serial_number>', methods=['GET'])
def get_device_by_serial(serial_number):
    """
    Get a device by serial number
    ---
    tags:
      - Devices
    parameters:
      - in: path
        name: serial_number
        type: string
        required: true
    responses:
      200:
        description: Device details
      404:
        description: Device not found
    """
    device = Device.query.filter_by(serial_number=serial_number).first()
    if not device:
        return {
            'error': 'Device not found',
            'status': 'failed'
        }, 404
    return {
        'data': device.to_dict(),
        'status': 'success'
    }, 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
