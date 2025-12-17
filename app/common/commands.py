"""
CLI Commands
Custom Flask CLI commands
"""
import click
from app import db
from app.models.user_model import User


def register_commands(app):
    """Register CLI commands with the application"""
    
    @app.cli.command()
    def init_db():
        """Initialize database"""
        db.create_all()
        click.echo('Database initialized')
    
    @app.cli.command()
    def drop_db():
        """Drop all database tables"""
        db.drop_all()
        click.echo('Database dropped')
    
    @app.cli.command()
    @click.option('--email', prompt=True)
    @click.option('--password', prompt=True, hide_input=True)
    @click.option('--name', prompt=True)
    @click.option('--admin', is_flag=True, default=False)
    def create_user(email, password, name, admin):
        """Create a new user"""
        if User.query.filter_by(email=email).first():
            click.echo('User already exists')
            return
        
        user = User(email=email, name=name, is_admin=admin)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        click.echo(f'User {email} created successfully')

