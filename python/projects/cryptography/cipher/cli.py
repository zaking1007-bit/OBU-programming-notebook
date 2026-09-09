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

    def start(self):
        self.logger.info("Application startup")
        print("Welcome to the Cipher Learning Tool")

        while self.running:
            self.show_main_menu()

            choice = input("Choose an Option: ").strip()

            if choice == "1":
                self.run_operation(constants.ENCRYPT)

            elif choice == "2":
                self.run_operation(constants.DECRYPT)

            elif choice == "3":
                self.exit_app()

            else:
                print("Invalid choice. Please type 1, 2, or 3.")

        # Assignment suggestion 1: build the menu loop and reprompt behavior.
        # Steps: print the choices, read input, call the matching action, and keep
        # looping until the exit choice changes self.running.

    def show_main_menu(self):
        # Implement the main menu
        print(" 1. Encrypt ")
        print(" 2. Decrypt ")
        print(" 3. Exit ")
        return
        
    def run_operation(self, action):
        # Implement selection of cipher
        self.logger.info("User action", action)
        cipher_name = self.get_cipher_choice()
        if cipher_name is None:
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

        # Assignment suggestion 9: connect the workflow steps and display the result.
        # Steps: collect the fields, build one result record, print the output,
        # log completion, and send the record to storage.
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

    def get_cipher_choice(self):
        # Implement code to ask the user for the cipher type
        categories = {
            "1" : "Caesar",
            "2" : "Substitution",
            "3" : "Vigenere"
        }

        print("Choose a Cipher:")
        print("1. Caesar")
        print("2. Substitution")
        print("3. Vigenere")
        print("4. Exit")

        choice = input("Type 1, 2, 3, or 4: ")

        if choice in categories:
            return categories[choice]
            #this references the "categories" from line 92
        else:
            print("Invalid Choice. Please Type 1, 2, or 3.")
        return None

    def get_input_text(self):

        # Assignment suggestion 2: implement the typed and file-input branches.
        # Steps: read the source choice, handle typed text, open the selected file,
        # report file errors, and return text plus its source information.
        # For reading from text, just display a message that this is not implemented

        return None, None, None

    def valid_text(self, text):
        # Assignment suggestion 3: write the validation rules and messages.
        # Steps: reject empty text, check each character, explain the problem to
        # the user, and return True only when the text is valid.
        return True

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
