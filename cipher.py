import string


def generate_key():
    plaintext_alphabet = string.ascii_uppercase
    cipher_alphabet = "QWERTYUIOPASDFGHJKLZXCVBNM"

    return dict(zip(plaintext_alphabet, cipher_alphabet))


def encrypt(plaintext):
    key = generate_key()

    ciphertext = ""

    for char in plaintext.upper():

        if char in key:
            ciphertext += key[char]
        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext):
    key = generate_key()

    reverse_key = {value: key for key, value in key.items()}

    plaintext = ""

    for char in ciphertext.upper():

        if char in reverse_key:
            plaintext += reverse_key[char]
        else:
            plaintext += char

    return plaintext

if __name__ == "__main__":

    message = input("Enter plaintext: ")

    encrypted = encrypt(message)

    print("\nCiphertext:")
    print(encrypted)

    decrypted = decrypt(encrypted)

    print("\nDecrypted text:")
    print(decrypted)