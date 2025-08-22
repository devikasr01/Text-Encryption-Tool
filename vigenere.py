def generate_key(text, key):
    key = list(key)
    if not key:
        raise ValueError("Key cannot be empty")
    while len(key) < len(text):
        key.append(key[len(key) % len(key)])
    return ''.join(key)

def encrypt(text, keyword):
    key = generate_key(text, keyword)
    result = ""
    for i in range(len(text)):
        char = text[i]
        k = key[i].lower()

        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(k) - ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)

        elif char.isdigit():
            shift = ord(k) % 10  # map key char to 0-9
            result += str((int(char) + shift) % 10)

        else:
            result += char  # keep punctuation, space, etc.

    return result

def decrypt(text, keyword):
    key = generate_key(text, keyword)
    result = ""
    for i in range(len(text)):
        char = text[i]
        k = key[i].lower()

        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(k) - ord('a')
            result += chr((ord(char) - base - shift + 26) % 26 + base)

        elif char.isdigit():
            shift = ord(k) % 10
            result += str((int(char) - shift + 10) % 10)

        else:
            result += char

    return result
