"""Run the IoT encryption demonstration."""

from cryptography.exceptions import InvalidTag

from src.encryption import decrypt_message, encrypt_message, generate_key
from src.iot_device import read_sensor, serialize_reading


def main() -> None:
    key = generate_key()
    reading = read_sensor()
    plaintext = serialize_reading(reading)

    nonce, ciphertext = encrypt_message(plaintext, key)

    print("=== IoT Encryption Demo ===")
    print(f"Device reading: {reading}")
    print(f"Encrypted payload (hex): {ciphertext.hex()}")

    recovered = decrypt_message(nonce, ciphertext, key)
    print(f"Decrypted payload: {recovered.decode('utf-8')}")

    print("\n=== Integrity check ===")
    altered = bytearray(ciphertext)
    altered[0] ^= 1

    try:
        decrypt_message(nonce, bytes(altered), key)
    except InvalidTag:
        print("Tampering detected: modified ciphertext was rejected.")
    else:
        print("WARNING: altered ciphertext was accepted.")


if __name__ == "__main__":
    main()
