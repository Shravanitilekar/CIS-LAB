def encrypt(text, key):
    result = ""
    text = text.replace(" ", "")

    for col in range(key):
        for i in range(col, len(text), key):
            result += text[i]

    return result


def decrypt(text, key):
    result = ""
    rows = len(text) // key
    extra = len(text) % key

    start = 0
    columns = []

    for col in range(key):
        size = rows + (1 if col < extra else 0)
        columns.append(text[start:start + size])
        start += size

    for row in range(rows + (1 if extra else 0)):
        for col in range(key):
            if row < len(columns[col]):
                result += columns[col][row]

    return result


text = input("Enter plaintext: ")
key = int(input("Enter key: "))

encrypted = encrypt(text, key)
print("Encrypted Text:", encrypted)

decrypted = decrypt(encrypted, key)
print("Decrypted Text:", decrypted)
