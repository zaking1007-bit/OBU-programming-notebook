"""A simple substitution cipher."""


class SubstitutionCipher:
    """Replace A-Z with the letters in a 26-letter key."""


    def check_key(self, key):
        # Assignment suggestion 5: validate the key and build reverse lookup.
        # Steps: check length, check that every character is a letter, check for
        # duplicates, then map each encrypted letter back to its alphabet letter.
        key = key.upper()
        if len(key) != 26 or not key.isalpha() or len(set(key)) != 26:
            raise ValueError("Substitution key must contain 26 unique letters")
        return key

    def encrypt(self, plaintext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        cipher_text = ""
        key = self.check_key(key)
        plaintext = plaintext.upper()
        for the_letter in plaintext:
            the_index = alphabet.index(the_letter)
            encrypted_letter = key[the_index]
            cipher_text = cipher_text + encrypted_letter
        return cipher_text

    def decrypt(self, ciphertext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        plaintext = ""
        key = self.check_key(key)

        for the_letter in ciphertext.upper():
            the_index = key.index(the_letter)
            plaintext = plaintext + alphabet[the_index]

        return plaintext
