"""Command-line interface for the local cipher application."""

from datetime import datetime

from cipher import constants
from cipher.ciphers import CaesarCipher, SubstitutionCipher, VigenereCipher
from cipher.utils.json_storage import JsonStorage
from cipher.utils.logger import Logger


class CipherCLI:
    """Ask for input, run a cipher, and save the result."""

    def __init__(self):
        self.logger = Logger()
        self.storage = JsonStorage()
        self.ciphers = {
            constants.CAESAR: CaesarCipher(),
            constants.SUBSTITUTION: SubstitutionCipher(),
            constants.VIGENERE: VigenereCipher(),
        }
        self.running = True

    # FR-CLI-01 Provide a menu-driven interface that 
    # repeatedly displays available actions until the user chooses to exit.
    def start(self):
        self.logger.info("Application startup")
        print("Welcome to the Cipher Learning Tool")

        self.show_main_menu()
        user_selection = self.get_menu_selection()

        while user_selection !="3":
            if user_selection == "1":
                  self.run_operation(constants.ENCRYPT)
            elif user_selection =="2":
                 self.run_operation(constants.DECRYPT)
            else:
                 print("Invalid selection. Please choose 1, 2, or 3: ")

            self.show_main_menu()
            user_selection = self.get_menu_selection()

        self.exit_app()

# FR-CLI-02
    # Allow the user to choose between encrypt, decrypt, and exit, 
    # and make the current action clear.
    def show_main_menu(self):
            # Implement the main menu
            print(" 1. Encrypt ")
            print(" 2. Decrypt ")
            print(" 3. Exit ")
            return

    def get_menu_selection(self):
            the_selection = input("Enter Selection: ")
            return the_selection

    def print_cipher_menu(self):
        print(" 1. Caesar ")
        print(" 2. Substitution ")
        print(" 3. Vigenere ")
        return

    def get_vigenere_cipher_key(self):
            the_key = input("Enter the Vigenere Cipher Keyword:")
            the_key = the_key.upper()
            if len(the_key) > 0 and the_key.isalpha():
                return the_key
            else: 
                print("ERROR - Keyword must contain only letters and cannot be empty")
                self.logger.error("Validation failure: Invalid Cipher key")
                return None


    def get_substitution_key(self):
        the_key = input("Enter the Substituion Cipher Key (26 characters with no repeated characters:")
        the_key = the_key.upper()
        if len(the_key) == 26 and len(set(the_key)) == 26 and the_key.isalpha():
            return the_key
        else:
            print("ERROR - violation of rules")
            self.logger.error("Validation Error: Invalid Substitution key")
            return None


    def get_caesaer_cipher_key(self):
        try:
            the_key = int(input("Enter the Caesar Cipher Key (must be a number between 0-25): "))
            if 0 <= the_key <= 25:
                self.logger.info("Caesar Key Accepted")
                return the_key
            else:
                print("Validation Error: Caesar Key was not a number between 0 and 25.")
                self.logger.error("Validation failure: Caesar key was not a number between 0-25")
        except ValueError:
            self.logger.error("Validation failure: Caesaer key was not a number")
            print("Error - Enter a Number")
            return None

    def run_operation(self, action):
        # Implement selection of cipher
        self.logger.info("User action", action)

        self.print_cipher_menu()
        cipher_selection = self.get_menu_selection()

       
        if cipher_selection == "1":
            cipher_name = constants.CAESAR
        elif cipher_selection == "2":
            cipher_name = constants.SUBSTITUTION
        elif cipher_selection == "3":
            cipher_name = constants.VIGENERE
        else:
            print("Invalid cipher selection.")
            self.logger.error("Validation Failure: invalid cipher selection")
            return 
        
        text, source_file, input_source = self.get_input_text()
        if text is None:
            return

        key = self.get_cipher_key(cipher_name)
        if key is None:
            return

        try:
            cipher = self.ciphers[cipher_name]
            if action == constants.ENCRYPT:
                output = cipher.encrypt(text, key)
            else:
                output = cipher.decrypt(text, key)
        except ValueError as error:
            print("Could not complete the operation:", error)
            self.logger.error("Cipher operation failed", str(error))
            return
        result = {
                "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                "action": action,
                "cipher": cipher_name,
                "input_source": input_source,
                "key": key,
                "input_text": text,
                "output_text": output,
                "status": "success",                
                }
        if source_file:
                    result["source_file"] = source_file
        
        print("Result:", output)
        self.logger.info("Cipher operation complete", cipher_name)
        self.save_result(result)
        

    def get_input_text(self):
        print("1. Type text")
        print("2. Read text from a file")
        choice = input("Choose an input source: ")

        if choice == "1":
            text = input("Enter text: ").strip()

            if self.valid_text(text):
                return text, None, constants.TYPED
            return None, None, None

        if choice == "2":
            file_path = input("Enter the File Path: ").strip()
            try:
                with open(file_path) as input_file:
                    text = input_file.read().strip()

                if self.valid_text(text):
                    return text, file_path, constants.FILE
                return None, None, None

            except OSError:
                print("Could not read that file.")
                self.logger.error("Runtime failure: could not read file")
                return None, None, None

        print("Invalid Input Source.")
        self.logger.error("Validation failure: invalid input source")
        return None, None, None
    
        # Assignment suggestion 9: connect the workflow steps and display the result.
        # Steps: collect the fields, build one result record, print the output,
        # log completion, and send the record to storage.
        
    
    def valid_text(self, text):
        if not text:
            print("Error - text cannot be empty")
            self.logger.error("Validation failure: empty text")
            return False
        if not text.isalpha():
            print("Error - text must contain letters only")
            self.logger.error("Validation failure: text contains non-letters")
            return False
        return True
    
        # Assignment suggestion 3: write the validation rules and messages.
        # Steps: reject empty text, check each character, explain the problem to
        # the user, and return True only when the text is valid.

    def get_cipher_key(self, cipher_name):
        # Implement code to get the cipher key
        # Check if it is a Caesar cipher then key a number
        # return

        # Implement code to get the non-cipher key
        # Ask the user for the key
        # If the cipher type is substituion, then check
        #   it is 26 characters
        #   it is only letters
        # If the cipher is vigenere, it must be letters
        # Return the key
        if cipher_name == constants.CAESAR:
            return self.get_caesaer_cipher_key()
        elif cipher_name == constants.SUBSTITUTION:
            return self.get_substitution_key()
        elif cipher_name == constants.VIGENERE:
            return self.get_vigenere_cipher_key()
        return None
        return

    def save_result(self, result):
        # Future implementation
        return

    def exit_app(self):
        print("Goodbye!")
        self.logger.info("Application shutdown")
        self.running = False

def main():
    CipherCLI().start()
