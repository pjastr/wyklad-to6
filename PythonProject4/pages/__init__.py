"""Page Objects package.

This package contains Page Object Model (POM) classes used in tests.
All modules are annotated with PEP 484 type hints to improve readability
and IDE assistance. Public classes are re-exported for convenience.
"""

from .base_page import BasePage
from .login_page import LoginPage
from .inventory_page import InventoryPage
from .cart_page import CartPage

__all__ = [
    "BasePage",
    "LoginPage",
    "InventoryPage",
    "CartPage",
]
