"""Orders of the Example Shop. Made up for practice: scan it, nobody has to run it."""
import hashlib
import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def order_number(order: bytes) -> str:
    """The short number that a customer sees on an order."""
    return hashlib.md5(order).hexdigest()[:8]


def new_storage_key() -> bytes:
    """The key under which the addresses of customers are stored."""
    return AESGCM.generate_key(bit_length=256)


def lock_address(storage_key: bytes, address: bytes) -> bytes:
    nonce = os.urandom(12)
    return nonce + AESGCM(storage_key).encrypt(nonce, address, None)


def new_archive_key():
    """The archive keeps old orders for ten years."""
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def lock_for_archive(archive_public_key, storage_key: bytes) -> bytes:
    """Whoever has the private archive key can open the storage key again."""
    if archive_public_key.key_size < 2048:
        raise ValueError("this archive key is too short")
    oaep = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
    return archive_public_key.encrypt(storage_key, oaep)
