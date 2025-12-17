"""
Authentication Service
Handles authentication business logic
"""
from app.models.user_model import User
from app.models.token_model import Token
from app import db
from app.common.exceptions import AuthenticationError, ValidationError, APIException
from sqlalchemy.exc import IntegrityError, DatabaseError
from flask import current_app


class AuthService:
    """Service for authentication operations"""
    
    def login(self, email, password):
        """
        Authenticate user and return token
        
        Args:
            email: User email
            password: User password
        
        Returns:
            dict: User data and token
        
        Raises:
            AuthenticationError: If credentials are invalid
        """
        user: User = User.query.filter_by(email=email).first()
        
        if not user or not user.check_password(password):
            raise AuthenticationError('Invalid email or password')
        
        if not user.is_active:
            raise AuthenticationError('Account is deactivated')
        
        # Create token using Token model
        token = Token.create_token(user.id, expires_in_hours=24)
        
        return {
            'user': user.to_dict(),
            'token': token.token,
            'expires_at': token.expires_at.isoformat(),
            'message': 'Login successful'
        }
    
    def register(self, data):
        """
        Register new user
        
        Args:
            data: User registration data
        
        Returns:
            dict: Created user data
        
        Raises:
            ValidationError: If user already exists or validation fails
        """
        # Check if user already exists
        if User.query.filter_by(email=data['email']).first():
            raise ValidationError('User with this email already exists')
        
        # Create new user
        user = User(
            email=data['email'],
            name=data['name']
        )
        user.set_password(data['password'])
        
        try:
            db.session.add(user)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            raise ValidationError('User with this email already exists')
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during registration: {str(e)}')
            raise APIException('Database error occurred during registration')
        
        return {
            'user': user.to_dict(),
            'message': 'Registration successful'
        }
    
    def logout(self, token_string=None):
        """
        Logout user (invalidate token)
        
        Args:
            token_string: Token to revoke (if None, revokes all user tokens)
        
        Returns:
            dict: Logout confirmation
        """
        from flask import g
        
        # Get current user from g (set by middleware)
        user_id = getattr(g, 'current_user_id', None)
        
        if token_string:
            # Revoke specific token
            Token.revoke_token(token_string)
        elif user_id:
            # Revoke all tokens for current user
            Token.revoke_user_tokens(user_id)
        
        return {
            'message': 'Logout successful'
        }

