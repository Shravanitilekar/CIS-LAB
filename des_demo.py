from Crypto.Cipher import DES

# 1. Secret key (must be exactly 8 characters)
key = b"12345678"

# 2. Message to hide (must be exactly 8 characters)
message = b"Hello123"

# 3. Lock (encrypt) the message
cipher = DES.new(key, DES.MODE_ECB)
encrypted = cipher.encrypt(message)
print("Encrypted:", encrypted.hex())

# 4. Unlock (decrypt) the message
decipher = DES.new(key, DES.MODE_ECB)
decrypted = decipher.decrypt(encrypted)
print("Decrypted:", decrypted.decode())