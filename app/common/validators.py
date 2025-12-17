"""
Common Validators
Input validation functions
"""
import re
from flask import request
from app.common.exceptions import ValidationError


def validate_email(email):
    """
    Validate email format
    
    Args:
        email: Email string
    
    Returns:
        bool: True if valid
    
    Raises:
        ValidationError: If email is invalid
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValidationError('Invalid email format')
    return True


def validate_password(password, min_length=8):
    """
    Validate password strength
    
    Args:
        password: Password string
        min_length: Minimum length
    
    Returns:
        bool: True if valid
    
    Raises:
        ValidationError: If password is invalid
    """
    if len(password) < min_length:
        raise ValidationError(f'Password must be at least {min_length} characters')
    
    if not re.search(r'[A-Z]', password):
        raise ValidationError('Password must contain at least one uppercase letter')
    
    if not re.search(r'[a-z]', password):
        raise ValidationError('Password must contain at least one lowercase letter')
    
    if not re.search(r'\d', password):
        raise ValidationError('Password must contain at least one number')
    
    return True


def validate_request(request_obj, required_fields=None, optional_fields=None):
    """
    Validate request data
    
    Args:
        request_obj: Flask request object
        required_fields: List of required field names
        optional_fields: List of optional field names
    
    Returns:
        dict: Validated data
    
    Raises:
        ValidationError: If validation fails
    """
    if not request_obj.is_json:
        raise ValidationError('Request must be JSON')
    
    data = request_obj.get_json() or {}
    
    # Check required fields
    if required_fields:
        missing_fields = [field for field in required_fields if field not in data or not data[field]]
        if missing_fields:
            raise ValidationError(f'Missing required fields: {", ".join(missing_fields)}')
    
    # Validate email if present
    if 'email' in data:
        validate_email(data['email'])
    
    # Validate password if present
    if 'password' in data:
        validate_password(data['password'])
    
    return data


def validate_pagination(page, per_page, max_per_page=100):
    """
    Validate pagination parameters
    
    Args:
        page: Page number
        per_page: Items per page
        max_per_page: Maximum items per page
    
    Returns:
        tuple: Validated (page, per_page)
    
    Raises:
        ValidationError: If validation fails
    """
    try:
        page = int(page) if page else 1
        per_page = int(per_page) if per_page else 10
    except (ValueError, TypeError):
        raise ValidationError('Invalid pagination parameters')
    
    if page < 1:
        raise ValidationError('Page must be greater than 0')
    
    if per_page < 1:
        raise ValidationError('Per page must be greater than 0')
    
    if per_page > max_per_page:
        raise ValidationError(f'Per page cannot exceed {max_per_page}')
    
    return page, per_page

