
# Fixed textbook RSA example.
# Educational parameters only.

p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

e = 17
d = pow(e, -1, phi)

message = 65

ciphertext = pow(message, e, n)
decrypted = pow(ciphertext, d, n)

print("RSA Mathematics Laboratory")
print("--------------------------")
print("Prime p:", p)
print("Prime q:", q)
print("Modulus:", n)
print("Totient:", phi)
print("Public exponent:", e)
print("Private exponent:", d)
print("Original message:", message)
print("Encrypted message:", ciphertext)
print("Decrypted message:", decrypted)

assert message == decrypted
print("Validation: PASSED")
