from cipher import encrypt, decrypt
from collections import Counter
import string
from visualization import display_histogram
from english_frequency import (
    ENGLISH_FREQUENCY,
    get_english_frequency_order
)
from cryptanalysis import analyze_mapping

def frequency_analysis(ciphertext):

    # Count only alphabetic characters
    frequency = Counter(
        char for char in ciphertext.upper()
        if char in string.ascii_uppercase
    )

    print("\n" + "=" * 50)
    print("              FREQUENCY ANALYSIS")
    print("=" * 50)

    print("\nFrequency Table")
    print("-" * 35)

    total_letters = sum(frequency.values())

    for letter in string.ascii_uppercase:
        count = frequency[letter]

        if total_letters > 0:
            percentage = (count / total_letters) * 100
        else:
            percentage = 0

        print(f"{letter} : {count:3d}  ({percentage:6.2f}%)")

    print("\nHistogram")
    print("-" * 35)

    for letter in string.ascii_uppercase:
        print(f"{letter} : {'*' * frequency[letter]}")

    if frequency:

        most_frequent = max(frequency, key=frequency.get)

        print("\n" + "-" * 35)
        print("Most Frequent Character :", most_frequent)
        print("Frequency               :", frequency[most_frequent])
        print("-" * 35)

    return frequency

    print("\nEnglish Frequency Comparison")
    print("-" * 35)

    english_order = get_english_frequency_order()

    print("English frequency order:")
    print(" ".join(english_order))

    print("\nMost frequent ciphertext character:")
    print(most_frequent)

    print("\nPossible match based on frequency:")
    print(english_order[0])

    print("\nNote:")
    print("This is only a statistical suggestion.")
    print("Frequency analysis does not guarantee the mapping.")

def main():

    print("=" * 60)
    print("     SUBSTITUTION CIPHER CRYPTANALYSIS SYSTEM")
    print("=" * 60)

    while True:

        print("\nMenu")
        print("-" * 30)
        print("1. Encrypt Plaintext")
        print("2. Analyze Ciphertext")
        print("3. Cryptanalysis Suggestions")
        print("4. Decrypt Ciphertext")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            plaintext = input("\nEnter plaintext: ")

            ciphertext = encrypt(plaintext)

            print("\nGenerated Ciphertext:")
            print(ciphertext)

        elif choice == "2":

            ciphertext = input("\nEnter ciphertext: ")

            frequency = frequency_analysis(ciphertext)

            display_histogram(frequency)

        elif choice == "3":

                ciphertext = input("\nEnter ciphertext: ")

                frequency = frequency_analysis(ciphertext)

                analyze_mapping(frequency)

        elif choice == "4":

            ciphertext = input("\nEnter ciphertext: ")

            plaintext = decrypt(ciphertext)

            print("\nDecrypted Plaintext:")
            print(plaintext)

        elif choice == "5":

            print("\nThank you for using the Cryptanalysis System.")
            break

        else:

            print("\nInvalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()