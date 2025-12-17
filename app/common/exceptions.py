"""
Custom Exceptions
Application-specific exception classes
"""


class APIException(Exception):
    """Base exception for API errors"""
    status_code = 500
    code = 'INTERNAL_ERROR'
    message = 'An error occurred'
    
    def __init__(self, message=None, code=None, status_code=None):
        if message:
            self.message = message
        if code:
            self.code = code
        if status_code:
            self.status_code = status_code
        super().__init__(self.message)


class ValidationError(APIException):
    """Validation error"""
    status_code = 400
    code = 'VALIDATION_ERROR'
    message = 'Validation failed'


class AuthenticationError(APIException):
    """Authentication error"""
    status_code = 401
    code = 'AUTHENTICATION_ERROR'
    message = 'Authentication failed'


class AuthorizationError(APIException):
    """Authorization error"""
    status_code = 403
    code = 'AUTHORIZATION_ERROR'
    message = 'Access denied'


class NotFoundError(APIException):
    """Resource not found error"""
    status_code = 404
    code = 'NOT_FOUND'
    message = 'Resource not found'


class ConflictError(APIException):
    """Resource conflict error"""
    status_code = 409
    code = 'CONFLICT'
    message = 'Resource conflict'

