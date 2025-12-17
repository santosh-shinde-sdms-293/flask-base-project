"""
Product Service
Handles product-related business logic
"""
from app.models.product_model import Product
from app import db
from app.common.exceptions import NotFoundError, ValidationError, APIException
from app.common.helpers import paginate_query
from sqlalchemy.exc import IntegrityError, DatabaseError
from flask import current_app
from app.common.constants import Validation


class ProductService:
    """Service for product operations"""
    
    def get_all_products(self, page=1, per_page=10, search=None):
        """
        Get paginated list of products
        
        Args:
            page: Page number
            per_page: Items per page
            search: Search query
        
        Returns:
            dict: Paginated product data
        """
        query = Product.query.filter_by(is_active=True)
        
        if search:
            query = query.filter(
                db.or_(
                    Product.name.ilike(f'%{search}%'),
                    Product.description.ilike(f'%{search}%')
                )
            )
        
        return paginate_query(query, page, per_page, 'products')
    
    def get_product_by_id(self, product_id):
        """
        Get product by ID
        
        Args:
            product_id: Product ID
        
        Returns:
            dict: Product data
        
        Raises:
            NotFoundError: If product not found
        """
        product = Product.query.get(product_id)
        
        if not product or not product.is_active:
            raise NotFoundError('Product not found')
        
        return {
            'product': product.to_dict(),
            'message': 'Product retrieved successfully'
        }
    
    def create_product(self, data):
        """
        Create new product
        
        Args:
            data: Product data
        
        Returns:
            dict: Created product data
        
        Raises:
            ValidationError: If validation fails
        """
        # Validate required fields
        if 'name' not in data or not data['name']:
            raise ValidationError('Product name is required')
        if 'price' not in data:
            raise ValidationError('Price is required')
        
        # Validate price is positive number
        try:
            price = float(data['price'])
            if price <= 0:
                raise ValidationError('Price must be greater than 0')
        except (ValueError, TypeError):
            raise ValidationError('Price must be a valid number')
        
        # Validate name length
        if len(data['name']) > Validation.PRODUCT_NAME_MAX_LENGTH:
            raise ValidationError(f'Product name cannot exceed {Validation.PRODUCT_NAME_MAX_LENGTH} characters')
        
        product = Product(
            name=data['name'],
            description=data.get('description'),
            price=price,
            stock_quantity=data.get('stock_quantity', 0),
            created_by=data.get('created_by')
        )
        
        try:
            db.session.add(product)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            raise ValidationError('Product creation failed due to database constraint')
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during product creation: {str(e)}')
            raise APIException('Database error occurred during product creation')
        
        return {
            'product': product.to_dict(),
            'message': 'Product created successfully'
        }
    
    def update_product(self, product_id, data):
        """
        Update product
        
        Args:
            product_id: Product ID
            data: Update data
        
        Returns:
            dict: Updated product data
        
        Raises:
            NotFoundError: If product not found
            ValidationError: If validation fails
        """
        product = Product.query.get(product_id)
        
        if not product:
            raise NotFoundError('Product not found')
        
        # Update fields
        if 'name' in data:
            product.name = data['name']
        if 'description' in data:
            product.description = data['description']
        if 'price' in data:
            try:
                price = float(data['price'])
                if price <= 0:
                    raise ValidationError('Price must be greater than 0')
                product.price = price
            except (ValueError, TypeError):
                raise ValidationError('Price must be a valid number')
        if 'stock_quantity' in data:
            try:
                stock_quantity = int(data['stock_quantity'])
                if stock_quantity < 0:
                    raise ValidationError('Stock quantity cannot be negative')
                product.stock_quantity = stock_quantity
            except (ValueError, TypeError):
                raise ValidationError('Stock quantity must be a valid integer')
        if 'is_active' in data:
            product.is_active = data['is_active']
        
        try:
            db.session.commit()
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during product update: {str(e)}')
            raise APIException('Database error occurred during product update')
        
        return {
            'product': product.to_dict(),
            'message': 'Product updated successfully'
        }
    
    def delete_product(self, product_id):
        """
        Delete product (soft delete)
        
        Args:
            product_id: Product ID
        
        Returns:
            dict: Deletion confirmation
        
        Raises:
            NotFoundError: If product not found
        """
        product = Product.query.get(product_id)
        
        if not product:
            raise NotFoundError('Product not found')
        
        # Soft delete
        product.is_active = False
        try:
            db.session.commit()
        except DatabaseError as e:
            db.session.rollback()
            current_app.logger.error(f'Database error during product deletion: {str(e)}')
            raise APIException('Database error occurred during product deletion')
        
        return {
            'message': 'Product deleted successfully'
        }

