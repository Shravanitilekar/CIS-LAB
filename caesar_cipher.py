def encrypt(text, key):
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    result = ""

    for char in text:
        if char in upper:
            position = upper.index(char)
            new_position = (position + key) % 26
            result += upper[new_position]

        elif char in lower:
            position = lower.index(char)
            new_position = (position + key) % 26
            result += lower[new_position]

        else:
            result += char

    return result


def decrypt(text, key):
    return encrypt(text, -key)


text = input("Enter plaintext: ")
key = int(input("Enter key: "))

encrypted = encrypt(text, key)
print("Encrypted Text:", encrypted)

decrypted = decrypt(encrypted, key)
print("Decrypted Text:", decrypted)