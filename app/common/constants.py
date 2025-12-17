"""
Application Constants
Centralized constants for the application
"""


class Pagination:
    """Pagination constants"""
    DEFAULT_PAGE_SIZE = 10
    MAX_PAGE_SIZE = 100


class Token:
    """Token constants"""
    DEFAULT_EXPIRY_HOURS = 24
    MAX_EXPIRY_HOURS = 720  # 30 days


class Validation:
    """Validation constants"""
    PASSWORD_MIN_LENGTH = 8
    EMAIL_MAX_LENGTH = 120
    NAME_MAX_LENGTH = 100
    PRODUCT_NAME_MAX_LENGTH = 200

