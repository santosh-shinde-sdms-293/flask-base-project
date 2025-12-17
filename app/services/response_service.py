"""
Response Service
Handles common API responses with standardized format
"""
from flask import jsonify


class ResponseService:
    """Service for generating standardized API responses"""
    
    @staticmethod
    def ok_200(data=None, message='Success'):
        """
        Generate 200 OK response
        
        Args:
            data: Response data
            message: Success message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': True,
            'message': message,
            'data': data
        }
        return jsonify(response), 200
    
    @staticmethod
    def created_201(data=None, message='Resource created successfully'):
        """
        Generate 201 Created response
        
        Args:
            data: Response data
            message: Success message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': True,
            'message': message,
            'data': data
        }
        return jsonify(response), 201
    
    @staticmethod
    def accepted_202(data=None, message='Request accepted'):
        """
        Generate 202 Accepted response
        
        Args:
            data: Response data
            message: Success message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': True,
            'message': message,
            'data': data
        }
        return jsonify(response), 202
    
    @staticmethod
    def no_content_204():
        """
        Generate 204 No Content response
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        return jsonify(None), 204
    
    @staticmethod
    def bad_request_400(message='Bad request', errors=None):
        """
        Generate 400 Bad Request response
        
        Args:
            message: Error message
            errors: List of validation errors
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'BAD_REQUEST'
        }
        if errors:
            response['errors'] = errors
        return jsonify(response), 400
    
    @staticmethod
    def unauthorized_401(message='Authentication required'):
        """
        Generate 401 Unauthorized response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'UNAUTHORIZED'
        }
        return jsonify(response), 401
    
    @staticmethod
    def forbidden_403(message='Access forbidden'):
        """
        Generate 403 Forbidden response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'FORBIDDEN'
        }
        return jsonify(response), 403
    
    @staticmethod
    def not_found_404(message='Resource not found', resource=None):
        """
        Generate 404 Not Found response
        
        Args:
            message: Error message
            resource: Resource name that was not found
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'NOT_FOUND'
        }
        if resource:
            response['resource'] = resource
        return jsonify(response), 404
    
    @staticmethod
    def method_not_allowed_405(message='Method not allowed'):
        """
        Generate 405 Method Not Allowed response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'METHOD_NOT_ALLOWED'
        }
        return jsonify(response), 405
    
    @staticmethod
    def conflict_409(message='Resource conflict'):
        """
        Generate 409 Conflict response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'CONFLICT'
        }
        return jsonify(response), 409
    
    @staticmethod
    def unprocessable_entity_422(message='Unprocessable entity', errors=None):
        """
        Generate 422 Unprocessable Entity response
        
        Args:
            message: Error message
            errors: List of validation errors
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'UNPROCESSABLE_ENTITY'
        }
        if errors:
            response['errors'] = errors
        return jsonify(response), 422
    
    @staticmethod
    def too_many_requests_429(message='Too many requests'):
        """
        Generate 429 Too Many Requests response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'TOO_MANY_REQUESTS'
        }
        return jsonify(response), 429
    
    @staticmethod
    def internal_server_error_500(message='Internal server error'):
        """
        Generate 500 Internal Server Error response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'INTERNAL_SERVER_ERROR'
        }
        return jsonify(response), 500
    
    @staticmethod
    def service_unavailable_503(message='Service unavailable'):
        """
        Generate 503 Service Unavailable response
        
        Args:
            message: Error message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': False,
            'error': message,
            'code': 'SERVICE_UNAVAILABLE'
        }
        return jsonify(response), 503
    
    @staticmethod
    def paginated_response(data, pagination_info, message='Success'):
        """
        Generate paginated response (200 OK with pagination)
        
        Args:
            data: List of items
            pagination_info: Pagination metadata
            message: Success message
        
        Returns:
            tuple: (jsonify response, status_code)
        """
        response = {
            'success': True,
            'message': message,
            'data': data,
            'pagination': pagination_info
        }
        return jsonify(response), 200

