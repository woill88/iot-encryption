# IoT Encryption

A small Python project demonstrating how an Internet of Things (IoT) device can protect sensor data before sending it to a server.

## Project idea

A simulated IoT sensor creates a reading (temperature, humidity, and device ID). The program encrypts the reading with **AES-256-GCM**, then decrypts it on the receiver side. AES-GCM provides confidentiality and integrity/authentication.

> This is an educational demonstration. For a real IoT deployment, use a secure key-management system, unique keys per device, authenticated device identity, TLS for transport, secure firmware updates, and appropriate access controls.

## Requirements

- Python 3.10 or newer
- `cryptography` package

## Setup

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python -m src.main
```

The demo will:
1. Generate a random 256-bit AES key for this run.
2. Create a sample IoT sensor message.
3. Encrypt the message.
4. Decrypt it and display the recovered data.
5. Demonstrate that modified ciphertext is rejected.

The generated key is intentionally temporary. The sender and receiver share the same key in this simple demonstration; real systems need secure provisioning and storage.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
iot-encryption/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── encryption.py
│   ├── iot_device.py
│   └── main.py
└── tests/
    └── test_encryption.py
```

## Security notes

- Never hard-code production encryption keys in source code or commit them to GitHub.
- AES-GCM requires a unique nonce for every encryption with the same key. This project generates a fresh 12-byte nonce each time.
- Do not disable authentication-tag verification.
- Use a managed secret store or hardware-backed key storage for real devices.
