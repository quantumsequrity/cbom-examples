"""Coupons of the Example Shop: a new file that a colleague adds. Made up for practice."""
from cryptography.hazmat.decrepit.ciphers.algorithms import ARC4
from cryptography.hazmat.primitives.ciphers import Cipher


def hide_number(key: bytes, number: bytes) -> bytes:
    """Hides the number of a coupon."""
    return Cipher(ARC4(key), mode=None).encryptor().update(number)
