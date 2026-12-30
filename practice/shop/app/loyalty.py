"""The numbers of the loyalty cards of the Example Shop. Made up for practice."""
from itertools import cycle

WORD = b"lantern"


def hide(card_number: bytes) -> bytes:
    """Hides the number before it is stored. A method that a colleague thought out."""
    return bytes(a ^ b for a, b in zip(card_number, cycle(WORD)))
