"""Run a small sandbox example from the repository root."""

def main_menu():
    return(f"1 Option 001\n2 Option 002\n")

def pre_vigenere_encypt(plaintext, key):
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

def pre_vigenere_decrypt(ciphertext, key):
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

def pre_substitution_encrypt(plaintext, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher_text = ""
    plaintext = plaintext.upper()
    for the_letter in plaintext:
        the_index = key.index[the_letter] # looking up the index of the plaintext in the key (number 0-25)
        encrypted_letter = alphabet[the_index] # the encrypted letter is now the letter at the index position in the alphabet
        cipher_text = encrypted_letter + cipher_text # the cipher text is the letter from the posittion of the alphabet + the alphabet that the key is 
    return cipher_text

def pre_substitution_decrypt(ciphertext, key):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        plaintext = ""

        for the_letter in ciphertext.upper():
            the_index = key.index(the_letter)
            plaintext = plaintext + alphabet[the_index]

        return plaintext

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

    pre_substitution_encrypt(text, key)
    pre_substitution_decrypt(text, -key)

    pre_vigenere_encypt(text, key)
    pre_vigenere_decrypt(text, -key)

#1.1 
def format_greeting(first, last, title):
    first = first.strip()
    first = first.title()
 
    last = last.strip()
    last = last.title()
    
    title = title.strip()
    title = title.title()
    return (f"Welcome, {title} {first} {last}! (Uppercase: {title.upper()} {first.upper()} {last.upper()})")
format_greeting(" john", " doe", "captain")

#1.2
def inspect_string(text):
    total_length = len(text)
    space_count = text.count(" ")
    length_no_spaces = total_length - space_count

    if text:
        first_character = text[0]
        last_character = text[-1]
    else:
        first_character = ""
        last_character = ""

    return (f"Total Length: {total_length}\n"
        f"Length (no spaces): {length_no_spaces}\n"
        f"First Char: {first_character}\n"
        f"Last Char: {last_character}\n"
        f"Space Count: {space_count}")


#2.1 - Substring Search & Frequency Counter
def analyze_substring(text, target):
    word_count = len(text.split())
    occurrences = text.count(target)
    first_index = text.find(target)
    replaced = text.replace(target, "[TARGET]")
    return (f"Word Count: {word_count}\n"
        f"Occurrences: {occurrences}\n"
        f"First Index: {first_index}\n"
        f"Replaced: {replaced}")

#2.2 String Slicer & Reverser
def reverse_string(text):
    inverted_text = text[::-1]
    return inverted_text

def slice_string(text, start, end, step):
    sliced_text = text[start:end:step]
    return sliced_text

if __name__ == "__main__":
    main()