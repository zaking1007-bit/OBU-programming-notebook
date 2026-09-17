"""A simple Vigenere cipher."""


class VigenereCipher:
    """Use a repeating key to shift each letter."""

    # Needs to be letters only, no numbers
    def check_key(self, key):
        key = key.upper()
        if key is not key.isalpha():
            return ("Invalid key. Must be a word")

    def encrypt(self, plaintext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        cipher_text = ""
        key = self.check_key(key)
        plaintext = plaintext.upper()

        return 

    def decrypt(self, text, key):
        return 

    def change_letters(self, text, key, direction):
        # Assignment suggestion 6: repeat the key and apply the arithmetic.
        # Steps: validate the key, use the text index modulo the key length,
        # convert text and key letters to numbers, then add or subtract the shift.

        return
