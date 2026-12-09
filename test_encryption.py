"""Unit tests for the encryption helpers."""

import unittest
from cryptography.exceptions import InvalidTag

from src.encryption import decrypt_message, encrypt_message, generate_key


class EncryptionTests(unittest.TestCase):
    def test_encrypt_then_decrypt(self):
        key = generate_key()
        message = b'{"temperature_c":24.6}'
        nonce, ciphertext = encrypt_message(message, key)
        self.assertNotEqual(ciphertext, message)
        self.assertEqual(decrypt_message(nonce, ciphertext, key), message)

    def test_tampered_ciphertext_is_rejected(self):
        key = generate_key()
        nonce, ciphertext = encrypt_message(b"sensor data", key)
        altered = bytearray(ciphertext)
        altered[-1] ^= 1
        with self.assertRaises(InvalidTag):
            decrypt_message(nonce, bytes(altered), key)

    def test_wrong_key_is_rejected(self):
        nonce, ciphertext = encrypt_message(b"sensor data", generate_key())
        with self.assertRaises(InvalidTag):
            decrypt_message(nonce, ciphertext, generate_key())


if __name__ == "__main__":
    unittest.main()
