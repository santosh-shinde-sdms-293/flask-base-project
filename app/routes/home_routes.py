"""
Home Routes
Routes for home page and about page
"""
from flask import render_template
from app.routes import main_bp


@main_bp.route('/')
def index():
    """Home page route"""
    return render_template('home/index.html')


@main_bp.route('/about')
def about():
    """About page route"""
    return render_template('home/about.html')

