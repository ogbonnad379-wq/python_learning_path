# Python allows you to specify a default value for the parameters in a function, creating a function that can be called with fewer or no arguments. 
# Add a third parameter named encrypt to your function and give it a default value of True.

def caesar(text, shift, encrypt=True): 
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    if encrypt:
        encrypted_text = text.translate(translation_table)
    else:
        decrypted_table = str.maketrans(shifted_alphabet, alphabet)
        encrypted_text = text.translate(decrypted_table)
    return encrypted_text