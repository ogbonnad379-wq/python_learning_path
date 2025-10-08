# now your code is reusable. However, the caesar function prints a message on the terminal and gives back None by default. To prove it, print encrypted_text at the end of your code.
def caesar(text, shift):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    encrypted_text = text.translate(translation_table)
    print(encrypted_text)
encrypted_text = caesar("freecodecamp", 3)
print(encrypted_text) # This will print None because the caesar function does not return any value