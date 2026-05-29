import pytest

from app.core.security import (
    create_access_token,
    decode_access_token,
    get_password_hash,
    verify_password,
)

pytestmark = pytest.mark.unit


def test_password_hash_and_verify():
    hashed = get_password_hash("secret123")
    assert hashed != "secret123"
    assert verify_password("secret123", hashed) is True
    assert verify_password("wrong", hashed) is False


def test_create_and_decode_access_token():
    token = create_access_token("admin@test.com")
    assert decode_access_token(token) == "admin@test.com"


def test_decode_invalid_token_returns_none():
    assert decode_access_token("invalid.token.value") is None
