"""
Common Helper Functions
Utility functions used across the application
"""
import uuid
import hashlib
import secrets
from datetime import datetime, timedelta
from functools import wraps
from flask import request
from sqlalchemy import func


def generate_uuid():
    """Generate a UUID string"""
    return str(uuid.uuid4())


def generate_token(user_id):
    """
    Generate authentication token for user
    In production, use JWT or similar secure token generation
    
    Args:
        user_id: User ID
    
    Returns:
        str: Authentication token
    """
    # This is a simple implementation
    # In production, use JWT or similar
    token_data = f"{user_id}:{datetime.utcnow().isoformat()}"
    token = hashlib.sha256(token_data.encode()).hexdigest()
    return token


def hash_string(text):
    """
    Hash a string using SHA256
    
    Args:
        text: String to hash
    
    Returns:
        str: Hashed string
    """
    return hashlib.sha256(text.encode()).hexdigest()


def generate_random_string(length=32):
    """
    Generate random string
    
    Args:
        length: Length of string
    
    Returns:
        str: Random string
    """
    return secrets.token_urlsafe(length)


def paginate_query(query, page=1, per_page=10, data_key='data'):
    """
    Paginate SQLAlchemy query
    
    Args:
        query: SQLAlchemy query object
        page: Page number (1-indexed)
        per_page: Items per page
        data_key: Key name for data in response
    
    Returns:
        dict: Paginated response
    """
    pagination = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    return {
        data_key: [item.to_dict() if hasattr(item, 'to_dict') else item for item in pagination.items],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        }
    }


def format_datetime(dt, format='%Y-%m-%d %H:%M:%S'):
    """
    Format datetime to string
    
    Args:
        dt: Datetime object
        format: Format string
    
    Returns:
        str: Formatted datetime
    """
    if dt is None:
        return None
    return dt.strftime(format)


def parse_datetime(date_string, format='%Y-%m-%d %H:%M:%S'):
    """
    Parse string to datetime
    
    Args:
        date_string: Date string
        format: Format string
    
    Returns:
        datetime: Parsed datetime
    """
    try:
        return datetime.strptime(date_string, format)
    except (ValueError, TypeError):
        return None


def get_client_ip():
    """
    Get client IP address from request
    
    Returns:
        str: Client IP address
    """
    if request.headers.get('X-Forwarded-For'):
        return request.headers.get('X-Forwarded-For').split(',')[0].strip()
    return request.remote_addr

