"""
API Blueprints
Handles all API endpoints
"""
from flask import Blueprint

api_bp = Blueprint('api', __name__)

# Import API routes to register them
from app.apis import auth_api, user_api, product_api

