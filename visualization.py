import matplotlib.pyplot as plt
import string


def display_histogram(frequency):

    letters = list(string.ascii_uppercase)
    values = [frequency[letter] for letter in letters]

    plt.figure(figsize=(12, 6))

    plt.bar(letters, values)

    plt.title("Frequency Analysis of Ciphertext")
    plt.xlabel("Alphabet")
    plt.ylabel("Frequency")

    plt.xticks(letters)

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.show()