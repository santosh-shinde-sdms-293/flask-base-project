"""
User Service
Handles user-related business logic
"""
from app.models.user_model import User
from app import db
from app.common.exceptions import NotFoundError, ValidationError, APIException
from app.common.helpers import paginate_query
from sqlalchemy.exc import IntegrityError, DatabaseError
from flask import current_app


class UserService:
    """Service for user operations"""
    
    def get_all_users(self, page=1, per_page=10, search=None):
        """
        Get paginated list of users
        
        Args:
            page: Page number
            per_page: Items per page
            search: Search query
        
        Returns:
            dict: Paginated user data
        """
        query = User.query
        
        if search:
            query = query.filter(
                db.or_(
                    User.name.ilike(f'%{search}%'),
                    User.email.ilike(f'%{search}%')
                )
            )
        
        return paginate_query(query, page, per_page, 'users')
    
    def get_user_by_id(self, user_id):
        """
        Get user by ID
        
        Args:
            user_id: User ID
        
        Returns:
            dict: User data
        
        Raises:
            NotFoundError: If user not found
        """
        user = User.query.get(user_id)
        
        if not user:
            raise NotFoundError('User not found')
        
        return {
            'user': user.to_dict(),
            'message': 'User retrieved successfully'
        }
    
    def update_user(self, user_id, data):
        """
        Update user
        
        Args:
            user_id: User ID
            data: Update data
        
        Returns:
            dict: Updated user data
        
        Raises:
            NotFoundError: If user not found
            ValidationError: If validation fails
        """
        user = User.query.get(user_id)
        
        if not user:
            raise NotFoundError('User not found')
        
        # Update fields
        if 'name' in data:
            user.name = data['name']
        if 'email' in data:
            # Check if email already exists
            existing_user = User.query.filter_by(email=data['email']).first()
            if existing_user and existing_user.id != user_id:
                raise ValidationError('Email already in use')
            user.email = data['email']
        if 'is_active' in data:
            user.is_active = data['is_active']
        
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            raise ValidationError('Email already in use')
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during user update: {str(e)}')
            raise APIException('Database error occurred during user update')
        
        return {
            'user': user.to_dict(),
            'message': 'User updated successfully'
        }
    
    def delete_user(self, user_id):
        """
        Delete user (soft delete by deactivating)
        
        Args:
            user_id: User ID
        
        Returns:
            dict: Deletion confirmation
        
        Raises:
            NotFoundError: If user not found
        """
        user = User.query.get(user_id)
        
        if not user:
            raise NotFoundError('User not found')
        
        # Soft delete
        user.is_active = False
        try:
            db.session.commit()
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during user deletion: {str(e)}')
            raise APIException('Database error occurred during user deletion')
        
        return {
            'message': 'User deleted successfully'
        }

