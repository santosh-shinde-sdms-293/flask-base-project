"""
Token Model
Defines the Token database model for storing authentication tokens
"""
from datetime import datetime, timedelta
from app import db
from app.common.helpers import generate_uuid


class Token(db.Model):
    """
    Token model for storing user authentication tokens
    """
    __tablename__ = 'tokens'
    
    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(255), unique=True, nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    expires_at = db.Column(db.DateTime, nullable=False, index=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship
    user = db.relationship('User', backref='tokens', lazy=True)
    
    def is_expired(self):
        """Check if token is expired"""
        return datetime.utcnow() > self.expires_at
    
    def is_valid(self):
        """Check if token is valid (active and not expired)"""
        return self.is_active and not self.is_expired()
    
    @staticmethod
    def create_token(user_id, expires_in_hours=24):
        """
        Create a new token for user
        
        Args:
            user_id: User ID
            expires_in_hours: Token expiration in hours
        
        Returns:
            Token: Created token instance
        """
        from app.common.helpers import generate_random_string
        
        token_string = generate_random_string(64)
        expires_at = datetime.utcnow() + timedelta(hours=expires_in_hours)
        
        token = Token(
            token=token_string,
            user_id=user_id,
            expires_at=expires_at
        )
        
        db.session.add(token)
        db.session.commit()
        
        return token
    
    @staticmethod
    def get_user_by_token(token_string):
        """
        Get user by token string
        
        Args:
            token_string: Token string
        
        Returns:
            User: User object if token is valid, None otherwise
        """
        token = Token.query.filter_by(token=token_string, is_active=True).first()
        
        if not token or not token.is_valid():
            return None
        
        return token.user
    
    @staticmethod
    def revoke_token(token_string):
        """
        Revoke a token (mark as inactive)
        
        Args:
            token_string: Token string to revoke
        """
        token = Token.query.filter_by(token=token_string).first()
        if token:
            token.is_active = False
            db.session.commit()
    
    @staticmethod
    def revoke_user_tokens(user_id):
        """
        Revoke all tokens for a user
        
        Args:
            user_id: User ID
        """
        Token.query.filter_by(user_id=user_id, is_active=True).update({'is_active': False})
        db.session.commit()
    
    def __repr__(self):
        return f'<Token {self.token[:10]}...>'

