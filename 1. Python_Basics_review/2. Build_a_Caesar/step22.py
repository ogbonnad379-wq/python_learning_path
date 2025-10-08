# You are going to use the parameter added in the previous step to determine if the function should encrypt the text passed to it (default behavior, encrypt=True), or if it should decrypt an encrypted message.

# Create an if statement that checks if encrypt is not truthy. Within the new if statement, set shift to - shift. This is necessary to enable the shift to take place in the opposite direction with respect to the encryption process.

def caesar(text, shift, encrypt=True):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    if not encrypt:
        shift = -shift
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    encrypted_text = text.translate(translation_table)
    return encrypted_text
encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)
