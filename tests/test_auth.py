"""
Unit tests for auth: validation, hashing.
"""
import pytest
from backend.auth import validate_email, validate_password, hash_password, check_password


def test_validate_email():
    assert validate_email('user@example.com') is True
    assert validate_email('invalid') is False
    assert validate_email('') is False


def test_validate_password():
    assert validate_password('short') is False
    assert validate_password('longenough') is True
    assert validate_password('') is False


def test_hash_and_check_password():
    pwd = 'testpassword123'
    h = hash_password(pwd)
    assert h != pwd
    assert check_password(pwd, h) is True
    assert check_password('wrong', h) is False
