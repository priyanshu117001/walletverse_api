# coding: utf-8

from fastapi.testclient import TestClient


from typing import List  # noqa: F401
from openapi_server.models.auth_response import AuthResponse  # noqa: F401
from openapi_server.models.cart import Cart  # noqa: F401
from openapi_server.models.cart_item import CartItem  # noqa: F401
from openapi_server.models.customization import Customization  # noqa: F401
from openapi_server.models.product import Product  # noqa: F401
from openapi_server.models.product_create import ProductCreate  # noqa: F401
from openapi_server.models.user import User  # noqa: F401
from openapi_server.models.user_create import UserCreate  # noqa: F401
from openapi_server.models.user_login import UserLogin  # noqa: F401


def test_auth_login_post(client: TestClient):
    """Test case for auth_login_post

    Login user and get JWT
    """
    user_login = {"password":"password","email":"email"}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/auth/login",
    #    headers=headers,
    #    json=user_login,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_auth_register_post(client: TestClient):
    """Test case for auth_register_post

    Register a new user
    """
    user_create = {"password":"password","email":"email","username":"username"}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/auth/register",
    #    headers=headers,
    #    json=user_create,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_cart_get(client: TestClient):
    """Test case for cart_get

    Get user’s cart
    """

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/cart",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_cart_post(client: TestClient):
    """Test case for cart_post

    Add item to cart
    """
    cart_item = {"quantity":0,"customization":{"gift":1,"color":"color","charm":"charm","design":"classic","leather_type":"leather_type","name_on_wallet":"name_on_wallet"},"product_id":"product_id"}

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/cart",
    #    headers=headers,
    #    json=cart_item,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_customizations_get(client: TestClient):
    """Test case for customizations_get

    Get customization options
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/customizations",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_products_get(client: TestClient):
    """Test case for products_get

    Get all products
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/products",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_products_post(client: TestClient):
    """Test case for products_post

    Add a new product (Admin only)
    """
    product_create = {"price":0.8008281904610115,"name":"name","description":"description","stock":6}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/products",
    #    headers=headers,
    #    json=product_create,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_users_me_get(client: TestClient):
    """Test case for users_me_get

    Get current logged in user
    """

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/users/me",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

