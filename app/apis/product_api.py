"""
Product API
Handles product-related API endpoints
"""
from flask import request, g
from app.apis import api_bp
from app.services.product_service import ProductService
from app.services.response_service import ResponseService
from app.common.validators import validate_request, validate_pagination
from app.common.decorators import api_response, login_required
from app.common.exceptions import AuthorizationError


@api_bp.route('/products', methods=['GET'])
@api_response
def get_products():
    """
    Get all products endpoint
    GET /api/products
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    search = request.args.get('search', '', type=str)
    
    product_service = ProductService()
    result = product_service.get_all_products(page=page, per_page=per_page, search=search)
    
    # Handle paginated response
    if 'pagination' in result:
        return ResponseService.paginated_response(
            data=result.get('products', []),
            pagination_info=result.get('pagination', {}),
            message='Products retrieved successfully'
        )
    
    return ResponseService.ok_200(data=result, message='Products retrieved successfully')


@api_bp.route('/products/<int:product_id>', methods=['GET'])
@api_response
def get_product(product_id):
    """
    Get product by ID endpoint
    GET /api/products/<product_id>
    """
    product_service = ProductService()
    result = product_service.get_product_by_id(product_id)
    
    return ResponseService.ok_200(data=result, message='Product retrieved successfully')


@api_bp.route('/products', methods=['POST'])
@api_response
@login_required
def create_product():
    """
    Create product endpoint
    POST /api/products
    """
    data = validate_request(request, required_fields=['name', 'price'])
    # Set created_by to current user
    data['created_by'] = g.current_user_id
    
    product_service = ProductService()
    result = product_service.create_product(data)
    
    return ResponseService.created_201(data=result, message='Product created successfully')


@api_bp.route('/products/<int:product_id>', methods=['PUT'])
@api_response
@login_required
def update_product(product_id):
    """
    Update product endpoint
    PUT /api/products/<product_id>
    """
    product_service = ProductService()
    product_result = product_service.get_product_by_id(product_id)
    
    # Check ownership - users can only update their own products (unless admin)
    product_data = product_result.get('product', {})
    if product_data.get('created_by') != g.current_user_id and not g.is_admin:
        raise AuthorizationError('You can only update your own products')
    
    data = validate_request(request)
    result = product_service.update_product(product_id, data)
    
    return ResponseService.ok_200(data=result, message='Product updated successfully')


@api_bp.route('/products/<int:product_id>', methods=['DELETE'])
@api_response
@login_required
def delete_product(product_id):
    """
    Delete product endpoint
    DELETE /api/products/<product_id>
    """
    product_service = ProductService()
    product_result = product_service.get_product_by_id(product_id)
    
    # Check ownership - users can only delete their own products (unless admin)
    product_data = product_result.get('product', {})
    if product_data.get('created_by') != g.current_user_id and not g.is_admin:
        raise AuthorizationError('You can only delete your own products')
    
    result = product_service.delete_product(product_id)
    
    return ResponseService.ok_200(data=result, message='Product deleted successfully')

