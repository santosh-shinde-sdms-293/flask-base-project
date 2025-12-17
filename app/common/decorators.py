"""
Common Decorators
Reusable decorators for routes and functions
"""
from functools import wraps
from flask import request, g
from app.common.exceptions import AuthenticationError, AuthorizationError
from app.common.middleware import authenticate_request


def login_required(f):
    """
    Decorator to require user authentication via Bearer token
    Validates Bearer token from Authorization header
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Authenticate request using Bearer token
        authenticate_request()
        
        # User is now available in g.current_user after authentication
        return f(*args, **kwargs)
    
    return decorated_function


def admin_required(f):
    """
    Decorator to require admin privileges
    Requires authentication first, then checks admin status
    """
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        # Check if user is admin (set by authenticate_request)
        if not getattr(g, 'is_admin', False):
            raise AuthorizationError('Admin access required')
        
        return f(*args, **kwargs)
    
    return decorated_function


def api_response(f):
    """
    Decorator to handle API responses and errors
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            from app.common.exceptions import APIException
            from app.services.response_service import ResponseService
            from flask import current_app
            from app.common.helpers import get_client_ip
            
            if isinstance(e, APIException):
                # Error handler mapping
                ERROR_HANDLERS = {
                    400: ResponseService.bad_request_400,
                    401: ResponseService.unauthorized_401,
                    403: ResponseService.forbidden_403,
                    404: ResponseService.not_found_404,
                    409: ResponseService.conflict_409,
                    422: ResponseService.unprocessable_entity_422,
                }
                
                # Log error with context
                current_app.logger.warning(
                    f'API Error: {e.message}',
                    extra={
                        'endpoint': request.endpoint,
                        'user_id': getattr(g, 'current_user_id', None),
                        'ip': get_client_ip(),
                        'status_code': e.status_code,
                        'error_code': e.code
                    }
                )
                
                # Get appropriate handler
                handler = ERROR_HANDLERS.get(
                    e.status_code,
                    lambda msg: ResponseService.internal_server_error_500(message=msg)
                )
                return handler(message=e.message)
            else:
                # Log unhandled errors
                current_app.logger.error(
                    f'Unhandled error in {request.endpoint}: {str(e)}',
                    extra={
                        'endpoint': request.endpoint,
                        'user_id': getattr(g, 'current_user_id', None),
                        'ip': get_client_ip()
                    },
                    exc_info=True
                )
                return ResponseService.internal_server_error_500(message='Internal server error')
    
    return decorated_function


def validate_json(f):
    """
    Decorator to ensure request contains JSON
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not request.is_json:
            from app.services.response_service import ResponseService
            return ResponseService.bad_request_400(message='Content-Type must be application/json')
        return f(*args, **kwargs)
    
    return decorated_function

