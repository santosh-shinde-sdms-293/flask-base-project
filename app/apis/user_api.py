"""
User API
Handles user-related API endpoints
"""
from flask import request, g, current_app
from app.apis import api_bp
import os
from app.services.user_service import UserService
from app.services.response_service import ResponseService
from app.common.validators import validate_request, validate_pagination
from app.common.decorators import api_response, login_required
from app.common.exceptions import AuthorizationError


@api_bp.route('/users', methods=['GET'])
@api_response
@login_required
def get_users():
    """
    Get all users endpoint
    GET /api/users
    """
    page = request.args.get('page', os.getenv('DEFAULT_PAGE_SIZE', 10), type=int)
    per_page = request.args.get('per_page', os.getenv('DEFAULT_PAGE_SIZE', 10), type=int)
    
    user_service = UserService()
    result = user_service.get_all_users(page=page, per_page=per_page)
    
    # Handle paginated response
    if 'pagination' in result:
        return ResponseService.paginated_response(
            data=result.get('users', []),
            pagination_info=result.get('pagination', {}),
            message='Users retrieved successfully'
        )
    
    return ResponseService.ok_200(data=result, message='Users retrieved successfully')


@api_bp.route('/users/<int:user_id>', methods=['GET'])
@api_response
@login_required
def get_user(user_id):
    """
    Get user by ID endpoint
    GET /api/users/<user_id>
    """
    user_service = UserService()
    result = user_service.get_user_by_id(user_id)
    
    return ResponseService.ok_200(data=result, message='User retrieved successfully')


@api_bp.route('/users/<int:user_id>', methods=['PUT'])
@api_response
@login_required
def update_user(user_id):
    """
    Update user endpoint
    PUT /api/users/<user_id>
    """
    # Check if user is updating themselves or is admin
    if user_id != g.current_user_id and not g.is_admin:
        raise AuthorizationError('You can only update your own profile')
    
    data = validate_request(request)
    
    user_service = UserService()
    result = user_service.update_user(user_id, data)
    
    return ResponseService.ok_200(data=result, message='User updated successfully')


@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
@api_response
@login_required
def delete_user(user_id):
    """
    Delete user endpoint
    DELETE /api/users/<user_id>
    """
    # Check if user is deleting themselves or is admin
    if user_id != g.current_user_id and not g.is_admin:
        raise AuthorizationError('You can only delete your own account')
    
    user_service = UserService()
    result = user_service.delete_user(user_id)
    
    return ResponseService.ok_200(data=result, message='User deleted successfully')

