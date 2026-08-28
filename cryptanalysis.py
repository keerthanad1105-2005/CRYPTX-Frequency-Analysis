import string
from english_frequency import ENGLISH_FREQUENCY


def get_frequency_order(frequency):
    """
    Sort ciphertext characters according to
    frequency in descending order.
    """

    return sorted(
        string.ascii_uppercase,
        key=lambda letter: frequency[letter],
        reverse=True
    )


def get_english_order():
    """
    Sort English alphabets according to
    standard English frequency.
    """

    return sorted(
        ENGLISH_FREQUENCY,
        key=ENGLISH_FREQUENCY.get,
        reverse=True
    )


def generate_suggestions(frequency):
    """
    Generate possible mappings between
    ciphertext characters and English characters.
    """

    cipher_order = get_frequency_order(frequency)
    english_order = get_english_order()

    suggestions = []

    for i in range(26):

        cipher_letter = cipher_order[i]

        english_letter = english_order[i]

        suggestions.append(
            (
                cipher_letter,
                frequency[cipher_letter],
                english_letter
            )
        )

    return suggestions


def generate_attack_mapping(frequency):
    """
    Generate a probable substitution mapping
    using frequency analysis.
    """

    cipher_order = get_frequency_order(frequency)
    english_order = get_english_order()

    mapping = {}

    for i in range(26):

        cipher_letter = cipher_order[i]
        english_letter = english_order[i]

        mapping[cipher_letter] = english_letter

    return mapping


def attack_ciphertext(ciphertext, frequency):
    """
    Attempt to decrypt ciphertext using
    frequency-based substitution mapping.
    """

    mapping = generate_attack_mapping(frequency)

    result = ""

    for char in ciphertext.upper():

        if char in mapping:
            result += mapping[char]
        else:
            result += char

    return result


def display_cryptanalysis(frequency):

    suggestions = generate_suggestions(frequency)

    print("\n" + "=" * 60)
    print("             CRYPTANALYSIS RESULTS")
    print("=" * 60)

    print(
        f"\n{'Cipher':<12}"
        f"{'Frequency':<12}"
        f"{'Possible Plaintext':<20}"
    )

    print("-" * 60)

    for cipher_letter, frequency_count, possible_plaintext in suggestions:

        print(
            f"{cipher_letter:<12}"
            f"{frequency_count:<12}"
            f"{possible_plaintext:<20}"
        )

    print("\n" + "-" * 60)

    print("SECURITY NOTE:")

    print(
        "The mappings are statistical predictions "
        "based on English letter frequency."
    )

    print(
        "They do not guarantee the actual plaintext."
    )

    print("-" * 60)