"""A simple Caesar cipher."""


class CaesarCipher:
    """Shift each letter by the requested number of places."""

    def encrypt(self, plaintext, key):
        # Assignment suggestion 4: implement letter shifting and wraparound.
        # Steps: convert a letter to a number, add the shift, use modulo 26,
        # convert back to a letter, and collect the letters in a list.
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        cipher_text = ""
        plaintext = plaintext.upper()
        
        for the_letter in plaintext:
            print("Encrypting the letter ", the_letter) #get each letter from the string and do something with it
            the_index = alphabet.index(the_letter) #"index" provides position of string in another string 
            print("The letter ", the_letter, "is postion (index)", the_index)
            the_index = (the_index + key) % 26 # "key" is from the def main / "modulo" (%) makes it wrap around back to the start 
            encrypted_letter = alphabet[the_index] # square bracket makes it pull the postion of the letter
            print("The Encrypted letter is ", encrypted_letter)
            cipher_text = cipher_text + encrypted_letter # the + just adds to the end of the string
            print("The cipher text is ", cipher_text)
        print("The final cipher text is ", cipher_text)
        return cipher_text

    def decrypt(self, ciphertext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        plain_text = ""
        ciphertext = ciphertext.upper()

        for the_letter in ciphertext:
            the_index = alphabet.index(the_letter)
            shifted_index = (the_index - key) % 26
            decrypted_letter = alphabet[shifted_index]
            plain_text += decrypted_letter

        return plain_text
