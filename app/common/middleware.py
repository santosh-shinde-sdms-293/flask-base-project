"""
Authentication Middleware
Handles Bearer token authentication for API requests
"""
from flask import request, g
from app.common.exceptions import AuthenticationError
from app.models.token_model import Token
from app.models.user_model import User


def authenticate_request():
    """
    Middleware to authenticate API requests using Bearer token
    Extracts token from Authorization header and validates it
    Sets current_user in Flask's g object if authentication succeeds
    
    Raises:
        AuthenticationError: If token is missing or invalid
    """
    # Skip authentication for public auth endpoints (login, register)
    if request.endpoint:
        endpoint_parts = request.endpoint.split('.')
        if len(endpoint_parts) > 1 and endpoint_parts[-1] in ['login', 'register']:
            return
    
    # Get Authorization header
    auth_header = request.headers.get('Authorization')
    
    if not auth_header:
        raise AuthenticationError('Authorization header is required')
    
    # Check if it's a Bearer token
    if not auth_header.startswith('Bearer '):
        raise AuthenticationError('Invalid authorization format. Use: Bearer <token>')
    
    # Extract token
    token_string = auth_header[7:]  # Remove 'Bearer ' prefix
    
    if not token_string:
        raise AuthenticationError('Token is required')
    
    # Validate token and get user
    user = Token.get_user_by_token(token_string)
    
    if not user:
        raise AuthenticationError('Invalid or expired token')
    
    if not user.is_active:
        raise AuthenticationError('User account is deactivated')
    
    # Set current user in Flask's g object
    g.current_user = user
    g.current_user_id = user.id
    g.is_admin = user.is_admin
    g.token = token_string


def get_current_user():
    """
    Get current authenticated user from Flask's g object
    
    Returns:
        User: Current user object or None
    """
    return getattr(g, 'current_user', None)


def require_auth():
    """
    Decorator function to require authentication
    Can be used as a before_request handler
    """
    try:
        authenticate_request()
    except AuthenticationError as e:
        from flask import jsonify
        return jsonify({
            'error': e.message,
            'code': e.code
        }), e.status_code

