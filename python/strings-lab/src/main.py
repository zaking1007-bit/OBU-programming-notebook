"""CIS 1713 - String Operations Lab.

Menu-driven CLI application demonstrating string manipulation, formatted
output, and modular application design. See PRD.md for full specifications.
"""


# ---------------------------------------------------------------------------
# Level 1: Basic String Formatting & Info
# ---------------------------------------------------------------------------

def format_greeting(first, last, title):
    """Return a formatted welcome message built from first, last, and title.
    return (f"Welcome, {title} {first} {last}! (Uppercase: {title.upper()} {first.upper()} {last.upper()})")
    format_greeting(" john", " doe", "captain")
    Example:
        format_greeting("  john  ", "doe", "captain")
        -> "Welcome, Captain John Doe! (Uppercase: CAPTAIN JOHN DOE)"
    """    
    first = first.strip().title()
    last = last.strip().title()
    title = title.strip().title()

    title_upper = title.upper()
    first_upper = first.upper()
    last_upper = last.upper()

    the_greeting = f"Welcome, {title} {first} {last}! (Uppercase: {title_upper} {first_upper} {last_upper})"

    return the_greeting

def inspect_string(text):
    """Return a multi-line summary of text length, first/last char, and spaces.
    Example:
        inspect_string("Hello CIS 1713!")
        -> "Total Length: 15\\nLength (no spaces): 13\\nFirst Char: H\\nLast Char: !\\nSpace Count: 2"
    """
    total_length = len(text)
    space_count = text.count(" ")
    length_no_spaces = total_length - space_count

    if text:
        first_character = text[0]
        last_character = text[-1]
    else:
        first_character = ""
        last_character = ""


    return(f"Total Length: {total_length}\n"
        f"Length (no spaces): {length_no_spaces}\n"
        f"First Char: {first_character}\n"
        f"Last Char: {last_character}\n"
        f"Space Count: {space_count}")
    
    
# ---------------------------------------------------------------------------
# Level 2: Search, Slice & Count
# ---------------------------------------------------------------------------

def analyze_substring(text, target):
    """Return a multi-line analysis of word count, occurrences, index, and replacement.

    Example:
        analyze_substring("the quick brown fox jumps over the lazy dog", "the")
        -> "Word Count: 9\\nOccurrences: 2\\nFirst Index: 0\\nReplaced: [TARGET] quick brown fox jumps over [TARGET] lazy dog"
    """
    word_count = len(text.split())
    occurrences = text.count(target)
    first_index = text.find(target)
    replaced = text.replace(target, "[TARGET]")

    return (f"Word Count: {word_count}\n"
        f"Occurrences: {occurrences}\n"
        f"First Index: {first_index}\n"
        f"Replaced: {replaced}")


def reverse_string(text):
    """Return text reversed.
    Example:
        reverse_string("Python") -> "nohtyP"
    """
    inverted_text = text[::-1]
    return inverted_text

    
def slice_string(text, start, end, step):
    """Return the slice text[start:end:step].
    Example:
        slice_string("ComputerScience", 0, 8, 1) -> "Computer"
    """
    sliced_text = text[start:end:step]
    return sliced_text

# ---------------------------------------------------------------------------
# Level 3: Validation & Parsing
# ---------------------------------------------------------------------------

def is_palindrome(text):
    """Return True if text is a palindrome ignoring case and punctuation.

    Example:
        is_palindrome("A man, a plan, a canal: Panama!") -> True
    """
    cleaned_text = ""
    lower = text.lower()

    for char in lower:
        if char.isalnum():
            cleaned_text = cleaned_text + char 

    if cleaned_text == cleaned_text[::-1]:
        return True
    else:
        return False

    

def validate_input_format(text):
    """Return a multi-line summary of alpha/digit/alnum/space/email checks.

    Example:
        validate_input_format("12345")
        -> "Alphabetic: False\\nNumeric: True\\nAlphanumeric: True\\nWhitespace: False\\nEmail Format: False"
    """

    alphabetic_text = text.isalpha()
    numeric_text = text.isdigit()
    alphanumeric_text = text.isalnum()
    white_space = text.isspace()
    email_format = (
        "@" in text
        and "." in text
        and not text.startswith("@")
        and not text.startswith(".")
        and not text.endswith("@")
        and not text.endswith(".")
    )
    return (
        f"Alphabetic: {alphabetic_text}\n"
        f"Numeric: {numeric_text}\n"
        f"Alphanumeric: {alphanumeric_text}\n"
        f"Whitespace: {white_space}\n"
        f"Email Format: {email_format}"
    )

# ---------------------------------------------------------------------------
# Level 4: Advanced Transformations & Text Encoders
# ---------------------------------------------------------------------------

def run_length_encode(text):
    """Return the run-length encoded form of text.

    Example:
        run_length_encode("aaabbc") -> "3a2b1c"
    """

    if text == "":
        return "" # If the text is empty, immediately return the empty string 

    current_char = text[0] # the first character in the text
    count = 1 # which character in the text we currently are 
    result = []

    for char in text[1:]: # checking the text starting with the second character 
        if char == current_char:
            count = count + 1 # if the character is the same as the previous, then add it to the count of the current character
        else:
            result.append(str(count) + current_char) # adds the completed group to the result list ## Append adds one item to the end of a list 
            current_char = char
            count = 1 

    result.append(str(count)+current_char)
    combined_results = "".join(result)

    return combined_results

def run_length_decode(rle_text):
    """Return the decoded plain text from a run-length encoded string.

    Example:
        run_length_decode("3a2b1c") -> "aaabbc"
    """
    if rle_text == "":
            return "" # If the text is empty, immediately return the empty string 
    
    current_number = ""
    decoded_output = []

    for char in rle_text:
        if char.isdigit():
            current_number = current_number + char
        else: 
            decoded_output.append(char * int(current_number))
            current_number = ""

    return "".join(decoded_output)


def to_pig_latin(sentence):
    """Return sentence translated to Pig Latin.

    Example:
        to_pig_latin("apple") -> "appleway"
    """
    pig_latin_sentence = []
    sentence = sentence.lower()
    words_in_sentence = sentence.split()
    vowel = "aeiouy"

    for word in words_in_sentence:
        if word[0] in vowel:
            pig_latin_sentence.append(word + "way")
        else:
            for index, char in enumerate(word):
                if char in vowel:
                    pig_latin_sentence.append(word[index:] + word[:index] + "ay")
                    break
    return " ".join(pig_latin_sentence)

# ---------------------------------------------------------------------------
# Input Helpers
# ---------------------------------------------------------------------------

def get_menu_choice(prompt, low, high):
    """Prompt until the user enters an integer between low and high (inclusive)."""
    while True:
        raw = input(prompt)
        try:
            choice = int(raw)
        except ValueError:
            print(f"[ERROR] Invalid input! Please enter a number between {low} and {high}.")
            continue
        if choice < low or choice > high:
            print(f"[ERROR] Invalid input! Please enter a number between {low} and {high}.")
            continue
        return choice


def get_int(prompt):
    """Prompt until the user enters a valid integer."""
    while True:
        raw = input(prompt)
        try:
            return int(raw)
        except ValueError:
            print("[ERROR] Invalid integer provided. Please enter numeric digits only.")


# ---------------------------------------------------------------------------
# Interactive Feature Actions
# ---------------------------------------------------------------------------

def run_name_greeting_formatter():
    """Feature 1.1: Prompt for name/title and print the formatted greeting."""
    # 1. Print the "--- Name & Greeting Formatter ---" header.
    # 2. Prompt for first name, last name, and title/honorific.
    # 3. Call format_greeting(first, last, title) to get the result.
    # 4. Print "[Result]" followed by the returned greeting.
    print("\n--- Name and Greeting Formatter ---") 
    first = input("\nEnter first name: ").strip().capitalize()
    last = input("Enter last name: ").strip().capitalize()
    title = input("Enter title/honorific: ").strip().capitalize()
    return (f"Welcome, {title} {first} {last}! (Uppercase: {title.upper()} {first.upper()} {last.upper()})")
    


def run_basic_string_inspector():
    """Feature 1.2: Prompt for text and print the string inspection summary."""
    # 1. Print the "--- Basic String Inspector ---" header.
    # 2. Prompt for a sentence or phrase.
    # 3. Call inspect_string(text) to get the summary.
    # 4. Print "[Inspection Results]" followed by the returned summary.
    print(" \n--- Basic String Inspector ---")
    text = input("Enter a sentence or phrase: ")
    result = inspect_string(text)

    print("\n[Inspection Results]")
    print(result)

def run_substring_search():
    """Feature 2.1: Prompt for text/target and print the substring analysis."""
    # 1. Print the "--- Substring Search & Frequency Counter ---" header.
    # 2. Prompt for the main text and the search target.
    # 3. Call analyze_substring(text, target) to get the analysis.
    # 4. Print "[Analysis Output]" followed by the returned analysis.
    print("\n--- Substring Search & Frequency Counter ---")
    text = input("\nEnter the main text: ")
    target = input("Enter the search target: ")
    result = analyze_substring(text, target)

    print("\n[Analysis Output]")
    print(result)

def run_slicer_reverser():
    """Feature 2.2: Prompt for text/start/end/step and print slicing results."""
    # 1. Print the "--- String Slicer & Reverser ---" header.
    # 2. Prompt for the text to slice.
    # 3. Use get_int(...) to prompt for start, end, and step indices
    #    (this already guards against non-integer input).
    # 4. Call reverse_string(text) and slice_string(text, start, end, step).
    # 5. Print "[Slicing Results]" with the original, reversed, and sliced text.
    print("\n--- String Slicer & Reverser ---")
    text = input("\nEnter text to slice: ")
    start = get_int("Enter start index: ")
    end = get_int("Enter end index: ")
    step = get_int("Enter step value: ")

    reversed_text = reverse_string(text)
    sliced_text = slice_string(text, start, end, step)

    print("\n[Slicing Results]")
    print(f"- Original Text   : {text}")
    print(f"- Reversed Text   : {reversed_text}")
    print(f"- Sliced Result   : {sliced_text}")
    raise NotImplementedError


def run_palindrome_checker():
    """Feature 3.1: Prompt for text and print the palindrome check result."""
    # 1. Print the "--- Strict Palindrome Checker ---" header.
    # 2. Prompt for the text to evaluate.
    # 3. Call is_palindrome(text) to get the result.
    # 4. Print "[Result]" followed by "Is Palindrome? <result>".
    print("\n--- Strict Palindrome Checker ---")

    text = input("Enter text to evaluate: ")
    lower = text.lower()

    cleaned_text = ""

    for char in lower:
        if char.isalnum():
            cleaned_text = cleaned_text + char 

    result = is_palindrome(text)

    print("\n[Result]")
    print(f'Cleaned text: "{cleaned_text}"')
    print(f'Reversed text: "{cleaned_text[::-1]}"')
    print(f"Is Palindrome? {result}")
          

def run_format_validator():
    """Feature 3.2: Prompt for text and print the format/content validation summary."""
    # 1. Print the "--- String Format & Content Validator ---" header.
    # 2. Prompt for the string to validate.
    # 3. Call validate_input_format(text) to get the summary.
    # 4. Print "[Validation Analysis]" followed by the returned summary.

    print("\n--- String Format & Content Validator ---")
    text = input("Enter string to validate: ")

    email_format = (
            "@" in text
            and "." in text
            and not text.startswith("@")
            and not text.startswith(".")
            and not text.endswith("@")
            and not text.endswith(".")
        )

    print("\n[Validation Analysis]")

    print(f"- Alphabetic Only (.isalpha()) : {text.isalpha()}")
    print(f"- Numeric Digits Only (.isdigit()) : {text.isdigit()}")
    print(f"- Alphanumeric (.isalnum()) : {text.isalnum()}")
    print(f"- Whitespace Only (.isspace()) : {text.isspace()}")
    print(f"- Valid Email Format Structure : {email_format}")


def run_length_encoder_action():
    """Feature 4.1: Prompt for plain text and print the run-length encoded output."""
    # 1. Print the "--- Run-Length Encoder ---" header.
    # 2. Prompt for the plain text to compress.
    # 3. Call run_length_encode(text) to get the encoded string.
    # 4. Print "[Encoded Output]" with the original text and compressed output.
    print("\n--- Run-Length Encoder ---")
    text = input("Enter plain text to compress: ")

    encoded = run_length_encode(text)

    print("\n[Encoded Output]")
    print(f"Original Text: {text}")
    print(f"Compressed RLE Output: {encoded}")


def run_length_decoder_action():
    """Feature 4.1: Prompt for an RLE string and print the decoded output."""
    # 1. Print the "--- Run-Length Decoder ---" header.
    # 2. Prompt for the RLE compressed string to decode.
    # 3. Call run_length_decode(rle_text) to get the decoded string.
    # 4. Print "[Decoded Output]" with the RLE input and decoded plain text.
    print("\n--- Run-Length Decoder ---")

    rle_text = input("Enter RLE compressed string to decode: ")

    decoded_text = run_length_decode(rle_text)

    print()
    print("\n[Decoded Output]")
    print("Compressed RLE Input :", rle_text)
    print("Decoded Plain Text  :", decoded_text)


def run_pig_latin_translator():
    """Feature 4.2: Prompt for a sentence and print the Pig Latin translation."""
    # 1. Print the "--- Pig Latin Translator ---" header.
    # 2. Prompt for the sentence to translate.
    # 3. Call to_pig_latin(sentence) to get the translation.
    # 4. Print "[Pig Latin Output]" with the original sentence and translated output.
    
    print("\n--- Pig Latin Translator ---")

    sentence = input("Enter sentence to translate: ")
    translation = to_pig_latin(sentence)

    print("\n[Pig Latin Output]")
    print(f"Original Sentence : {sentence}")
    print(f"Translated Output : {translation}")

# ---------------------------------------------------------------------------
# Interactive Menus
# ---------------------------------------------------------------------------

def main_menu():
    """Display the main menu and dispatch to the selected level submenu."""
    # 1. Loop until the user chooses to exit:
    #    a. Print the main menu banner (title, options 1-5, separators) per PRD section 3.
    #    b. Use get_menu_choice(...) to get a validated choice between 1 and 5.
    #    c. Dispatch: 1 -> level_1_menu(), 2 -> level_2_menu(), 3 -> level_3_menu(),
    #       4 -> level_4_menu(), 5 -> print a closing message and exit the loop.
    while True:
        print("\n========================================")
        print("   CIS 1713 - String Operations Lab")
        print("========================================")

        print("1. Basic String Formatting & Info (Level 1)")
        print("2. Search, Slice & Count (Level 2)")
        print("3. Validation & Parsing (Level 3)")
        print("4. Advanced Transformations & Text Encoders (Level 4)")
        print("5. Exit Application")
        print("========================================")

        menu_choice = input("Enter menu choice (1-5): ")

        if menu_choice == "1":
            level_1_menu()
        elif menu_choice == "2":
            level_2_menu()
        elif menu_choice == "3":
            level_3_menu()
        elif menu_choice == "4":
            level_4_menu()
        elif menu_choice == "5":
            print("Leaving Application, Goodbye!")
            return
        else:
            print("Invalid Selection. Please select a number 1-5.")


def level_1_menu():
    """Display Level 1 submenu and dispatch to Feature 1.1 / 1.2."""
    # 1. Loop until the user chooses to return to the main menu:
    #    a. Print the Level 1 submenu banner per PRD section 3.
    #    b. Use get_menu_choice(...) to get a validated choice between 1 and 3.
    #    c. Dispatch: 1 -> run_name_greeting_formatter(), 2 -> run_basic_string_inspector(),
    #       3 -> exit the loop (return to main menu).
    while True: 
        print("\n----------------------------------------")
        print("   LEVEL 1: Basic Formatting & Info")
        print("----------------------------------------")

        print("1. Name & Greeting Formatter")
        print("2. Basic String Inspector")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            run_name_greeting_formatter()
        elif menu_choice == "2":
            run_basic_string_inspector()
        elif menu_choice == "3":
            print("Returning to Main Menu")
            return
        else:
            print("Invalid Selection. Please select a number 1-3.")


def level_2_menu():
    """Display Level 2 submenu and dispatch to Feature 2.1 / 2.2."""
    # 1. Loop until the user chooses to return to the main menu:
    #    a. Print the Level 2 submenu banner per PRD section 3.
    #    b. Use get_menu_choice(...) to get a validated choice between 1 and 3.
    #    c. Dispatch: 1 -> run_substring_search(), 2 -> run_slicer_reverser(),
    #       3 -> exit the loop (return to main menu).
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 2: Search, Slice & Count")
        print("----------------------------------------")

        print("1. Substring Search & Frequency Counter")
        print("2. String Slicer & Reverser")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            run_substring_search()
        elif menu_choice == "2":
            run_slicer_reverser()
        elif menu_choice == "3":
            print("Returning to Main Menu")
            return
        else:
            print("Invalid Selection. Please select a number 1-3.")


def level_3_menu():
    """Display Level 3 submenu and dispatch to Feature 3.1 / 3.2."""
    # 1. Loop until the user chooses to return to the main menu:
    #    a. Print the Level 3 submenu banner per PRD section 3.
    #    b. Use get_menu_choice(...) to get a validated choice between 1 and 3.
    #    c. Dispatch: 1 -> run_palindrome_checker(), 2 -> run_format_validator(),
    #       3 -> exit the loop (return to main menu).
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 3: Validation & Parsing")
        print("----------------------------------------")

        print("1. Strict Palindrome Checker")
        print("2. String Format & Content Validator")
        print("3. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-3): ")

        if menu_choice == "1":
            run_palindrome_checker()
        elif menu_choice == "2":
            run_format_validator()
        elif menu_choice == "3":
            print("Returning to Main Menu")
            return
        else:
            print("Invalid Selection. Please select a number 1-3.")

def level_4_menu():
    """Display Level 4 submenu and dispatch to Feature 4.1 / 4.2."""
    # 1. Loop until the user chooses to return to the main menu:
    #    a. Print the Level 4 submenu banner per PRD section 3.
    #    b. Use get_menu_choice(...) to get a validated choice between 1 and 4.
    #    c. Dispatch: 1 -> run_length_encoder_action(), 2 -> run_length_decoder_action(),
    #       3 -> run_pig_latin_translator(), 4 -> exit the loop (return to main menu).
    while True:
        print("\n----------------------------------------")
        print("   LEVEL 4: Advanced Transformations")
        print("----------------------------------------")

        print("1. Run-Length Encoder")
        print("2. Run-Length Decoder")
        print("3. Pig Latin Translator")
        print("4. Return to Main Menu")
        print("----------------------------------------")

        menu_choice = input("Enter choice (1-4): ")

        if menu_choice == "1":
            run_length_encoder_action()
        elif menu_choice == "2":
            run_length_decoder_action()
        elif menu_choice == "3":
            run_pig_latin_translator()
        elif menu_choice == "4":
            print("Returning to Main Menu. Goodbye!")
            return
        else:
            print("Invalid selection. Please choose a number from 1 to 4.")


def main():
    """Entry point: run the main menu loop."""
    main_menu()


if __name__ == "__main__":
    main()
