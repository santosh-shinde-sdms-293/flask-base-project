"""
Authentication API
Handles authentication-related API endpoints
"""
from flask import request, g
from app.apis import api_bp
from app.services.auth_service import AuthService
from app.services.response_service import ResponseService
from app.common.validators import validate_request
from app.common.decorators import api_response, login_required


@api_bp.route('/auth/login', methods=['POST'])
@api_response
def login():
    """
    User login endpoint
    POST /api/auth/login
    """
    data = validate_request(request, required_fields=['email', 'password'])
    
    auth_service = AuthService()
    result = auth_service.login(data['email'], data['password'])
    
    return ResponseService.ok_200(data=result, message='Login successful')


@api_bp.route('/auth/register', methods=['POST'])
@api_response
def register():
    """
    User registration endpoint
    POST /api/auth/register
    """
    data = validate_request(request, required_fields=['email', 'password', 'name'])
    
    auth_service = AuthService()
    result = auth_service.register(data)
    
    return ResponseService.created_201(data=result, message='Registration successful')


@api_bp.route('/auth/logout', methods=['POST'])
@api_response
@login_required
def logout():
    """
    User logout endpoint
    POST /api/auth/logout
    Requires Bearer token authentication
    """
    # Extract token from Authorization header
    auth_header = request.headers.get('Authorization', '')
    token_string = auth_header[7:] if auth_header.startswith('Bearer ') else None
    
    auth_service = AuthService()
    result = auth_service.logout(token_string)
    
    return ResponseService.ok_200(data=result, message='Logout successful')

