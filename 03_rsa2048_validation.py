
from cryptography.hazmat.primitives.asymmetric import (
    rsa,
    padding
)
from cryptography.hazmat.primitives import hashes

# Generate a fresh local RSA-2048 key.
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

message = b"RSA research lab"

oaep = padding.OAEP(
    mgf=padding.MGF1(hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None
)

# Encrypt the same plaintext twice.
ciphertext1 = public_key.encrypt(message, oaep)
ciphertext2 = public_key.encrypt(message, oaep)

# Validate using the original private key.
decrypted = private_key.decrypt(ciphertext1, oaep)

print("RSA-2048 Validation")
print("-------------------")
print("Key size:", public_key.key_size)
print("Ciphertext bytes:", len(ciphertext1))
print("Ciphertexts different:",
      ciphertext1 != ciphertext2)
print("Decryption successful:",
      decrypted == message)

assert decrypted == message
assert ciphertext1 != ciphertext2

print("All validation tests passed.")
