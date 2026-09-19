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
        plaintext = plaintext.upper()
        key = key.upper()
        key_position = 0 ## the postion of a letter within the keyword (key)

        for the_letter in plaintext:
            key_character = key[key_position] # key[key_position] selects one character from the keyword (key)
            key_index = alphabet.index(key_character) # where the key character appears in the index of the alphabet (a number for the letter like in Caesar)
            the_index = alphabet.index(the_letter) # finds the plain text's position in the alphabet 
            encrypted_position = (the_index + key_index)%26
            encrypted_letter = alphabet[encrypted_position] #converts the calculated letter from line 17, and makes it back into a number value 
            cipher_text = cipher_text + encrypted_letter # add letter from line 18 to the cipher_text
            key_position = key_position + 1
            if key_position >= len(key):
                key_position = 0 
        return cipher_text

    def decrypt(self, ciphertext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        plain_text = ""
        ciphertext = ciphertext.upper()
        key = key.upper()
        key_position = 0

        for the_letter in ciphertext:
            key_character = key[key_position]
            key_index = alphabet.index(key_character)
            the_index = alphabet.index(the_letter)
            decrypted_position = (the_index - key_index) % 26
            decrypted_letter = alphabet[decrypted_position]
            plain_text = plain_text + decrypted_letter
            key_position = key_position + 1
            if key_position >= len(key):
                key_position = 0

        return plain_text

    def change_letters(self, text, key, direction):
        # Assignment suggestion 6: repeat the key and apply the arithmetic.
        # Steps: validate the key, use the text index modulo the key length,
        # convert text and key letters to numbers, then add or subtract the shift.

        return
