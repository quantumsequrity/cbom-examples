"""Tests of orders.py. They run on the developer's device, never in the shop."""
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa

import orders


def test_order_number_is_short():
    assert len(orders.order_number(b"3 lamps")) == 8


def test_a_short_archive_key_is_refused():
    short_key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    with pytest.raises(ValueError):
        orders.lock_for_archive(short_key.public_key(), bytes(32))
