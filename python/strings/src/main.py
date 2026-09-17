"""Run a small sandbox example from the repository root."""

def main_menu():
    return(f"1 Option 001\n2 Option 002\n")

def pre_vigenere_encypt(plaintext, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher_text = ""
    plaintext = plaintext.upper()
    key = key.upper()
    key_position = 0

    for the_letter in plaintext:
        key_character = key[key_position] # key[key_position] selects one character from the keyword (key)
        key_index = alphabet.index(key_character) # where the key character appears in the index of the alphabet (a number for the letter like in Caesar)
        
        

    return cipher_text

def pre_substitution_encrypt(plaintext, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher_text = ""
    plaintext = plaintext.upper()
    for the_letter in plaintext:
        the_index = key.index[the_letter] # looking up the index of the plaintext in the key (number 0-25)
        encrypted_letter = alphabet[the_index] # the encrypted letter is now the letter at the index position in the alphabet
        cipher_text = encrypted_letter + cipher_text # the cipher text is the letter from the posittion of the alphabet + the alphabet that the key is 
    return cipher_text

def pre_caesar_encrypt(plaintext, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" 
    cipher_text = "" #storing encrypted plaintext in this variable 
    plaintext = plaintext.upper()
    for the_letter in plaintext: #looping over each character in the text. WILL NEED FOR OTHER CIPHERS
        print("Encrypting the letter ", the_letter) #get each letter from the string and do something with it
        the_index = alphabet.index(the_letter) #"index" provides position of string in another string - Like a search method 
        print("The letter ", the_letter, "is postion (index)", the_index)
        the_index = (the_index + key) % 26 # "key" is from the def main / "modulo" (%) makes it wrap around back to the start 
        encrypted_letter = alphabet[the_index] # square bracket makes it pull the postion of the letter - grabs whatever letter is in the alphabet at the key index
        print("The Encrypted letter is ", encrypted_letter)
        cipher_text = cipher_text + encrypted_letter # the + just adds to the end of the string one character at a time
        print("The cipher text is ", cipher_text)
    print("The final cipher text is ", cipher_text)

def main():
    """Print the result of a sample calculation."""
    # print(main_menu())
    text = input("Enter the plaintext (letters only): ") # gets the plaintext that is asked under def pre_caesar_encrpyt
    print("The User entered Plain text: ", text) #displays to the terminal 

    key = int(input("Enter the Caesar Key (numbers only: )")) #"int" forces key to be an integer
    print("the user entered the key: ", key)

    pre_caesar_encrypt(text, key)
    pre_caesar_encrypt(text, -key) #decryption is "-key". it just reverses (negates) the key (int)

if __name__ == "__main__":
    main()