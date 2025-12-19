"""
Error Handlers
Global error handlers for the application
"""
from app.common.exceptions import APIException
from app.services.response_service import ResponseService


def register_error_handlers(app):
    """Register all error handlers with the application"""
    
    @app.errorhandler(APIException)
    def handle_api_exception(e):
        """Handle API exceptions"""
        # Map exception status codes to response service methods
        status_code = e.status_code
        
        if status_code == 400:
            return ResponseService.bad_request_400(message=e.message)
        elif status_code == 401:
            return ResponseService.unauthorized_401(message=e.message)
        elif status_code == 403:
            return ResponseService.forbidden_403(message=e.message)
        elif status_code == 404:
            return ResponseService.not_found_404(message=e.message)
        elif status_code == 409:
            return ResponseService.conflict_409(message=e.message)
        elif status_code == 422:
            return ResponseService.unprocessable_entity_422(message=e.message)
        else:
            # Default error response
            response = {
                'success': False,
                'error': e.message,
                'code': e.code
            }
            from flask import jsonify
            return jsonify(response), status_code
    
    @app.errorhandler(404)
    def handle_not_found(e):
        """Handle 404 errors"""
        from flask import request, render_template
        
        # Return JSON for API routes, HTML for others
        if request.path.startswith('/api'):
            return ResponseService.not_found_404(message='Resource not found')
        else:
            # Return HTML 404 page for non-API routes
            return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def handle_internal_error(e):
        """Handle 500 errors"""
        return ResponseService.internal_server_error_500(message='Internal server error')
    
    @app.errorhandler(400)
    def handle_bad_request(e):
        """Handle 400 errors"""
        return ResponseService.bad_request_400(message='Bad request')

