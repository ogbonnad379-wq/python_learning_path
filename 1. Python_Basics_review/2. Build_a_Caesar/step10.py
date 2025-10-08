# The message has been encrypted. The next step will be making your code reusable in case you wanted to encrypt different messages.For that, you'll need to create a function. 

# Create a function named caesar. Put all your existing code within the function body. Pay attention to keep the same indentation level for all of the lines within the function body.

def caesar():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    shift = 5
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet, shifted_alphabet)
    text = "hello world"
    encrypted_text = text.translate(translation_table)
    print(encrypted_text)