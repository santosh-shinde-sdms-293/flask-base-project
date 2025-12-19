"""
Main Routes Blueprint
Handles all main application routes (non-API)
"""
from flask import Blueprint

main_bp = Blueprint('main', __name__)

# Import routes to register them
from app.routes import home_routes, dashboard_routes

