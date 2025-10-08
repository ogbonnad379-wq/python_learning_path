# The isinstance() function returns True if its first argument is an instance of the second argument, and False otherwise.

# Replace the current condition of your if statement with an isinstance() call. Pass in shift as the first argument, and int as the second argument. 

def caesar(text, shift):
    if  isinstance(shift, int):
        return 'Shift must be an integer value.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    return text.translate(translation_table)
encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)