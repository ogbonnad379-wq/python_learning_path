# the not operator is a unary logical operator that negates an expression

# Use the not operator to fix the condition of the if statement so that your function returns Shift must be an integer value. when shift is not an integer.

def caesar(text, shift):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    return text.translate(translation_table)
encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)