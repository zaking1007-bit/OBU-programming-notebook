print(17/5)
print(17//5)
print(17%5)
print(-7%2)

def reverse_digits(text):
    cleaned = ""

    if text.isalpha(): # no digits, just alphabetic 
        return "" # return empty string

    for char in text: 
        if char.isdigit(): # if the character is a digit
            cleaned = char + cleaned # add it to cleaned so that the first digit is at the end 

    return cleaned 