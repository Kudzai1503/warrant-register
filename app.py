from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'postgresql://postgres:password@db:5432/flask_db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define User model
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email
        }

@app.route('/api/hello', methods=['GET'])
def hello():
    """GET endpoint that returns a simple greeting"""
    return {
        'message': 'Hello, World!',
        'status': 'success'
    }, 200

@app.route('/api/users', methods=['GET'])
def get_users():
    """GET endpoint that returns all users from database"""
    users = User.query.all()
    return {
        'data': [user.to_dict() for user in users],
        'count': len(users)
    }, 200

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """GET endpoint that returns a specific user"""
    user = User.query.get(user_id)
    if not user:
        return {'error': 'User not found'}, 404
    return {'data': user.to_dict()}, 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
