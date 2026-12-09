"""Authenticated encryption helpers for the IoT demo."""

import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

NONCE_SIZE = 12
KEY_SIZE = 32  # 256 bits


def generate_key() -> bytes:
    """Create a cryptographically secure 256-bit AES key."""
    return AESGCM.generate_key(bit_length=256)


def encrypt_message(plaintext: bytes, key: bytes) -> tuple[bytes, bytes]:
    """Encrypt bytes and return (nonce, ciphertext_with_authentication_tag)."""
    if len(key) != KEY_SIZE:
        raise ValueError("AES-256-GCM requires a 32-byte key.")

    nonce = os.urandom(NONCE_SIZE)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, None)
    return nonce, ciphertext


def decrypt_message(nonce: bytes, ciphertext: bytes, key: bytes) -> bytes:
    """Decrypt and authenticate a message; raises InvalidTag if altered."""
    if len(key) != KEY_SIZE:
        raise ValueError("AES-256-GCM requires a 32-byte key.")
    if len(nonce) != NONCE_SIZE:
        raise ValueError("AES-GCM nonce must be 12 bytes.")

    return AESGCM(key).decrypt(nonce, ciphertext, None)
