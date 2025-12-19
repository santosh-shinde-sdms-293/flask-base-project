"""
Dashboard Routes
Routes for dashboard page
"""
from flask import render_template
from app.routes import main_bp


@main_bp.route('/dashboard')
def dashboard():
    """Dashboard page route"""
    return render_template('dashboard/index.html')

