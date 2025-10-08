# Declare two functions named encrypt and decrypt, both with text and shift parameters.

# You'll use encrypt for the encryption process, and decrypt for the decryption, labeling the two actions with a descriptive name.

# Return a caesar call passing in text and shift from both your new functions, but make sure to pass in also False as the third argument for the decrypt function.

def caesar(text, shift, encrypt=True):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    if not encrypt:
        shift = -shift
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    encrypted_text = text.translate(translation_table)
    return encrypted_text
# Wrapper function for encryption
def encrypt(text, shift):
    return caesar(text, shift)

# Wrapper function for decryption
def decrypt(text, shift):
    return caesar(text, shift, False)
encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)

