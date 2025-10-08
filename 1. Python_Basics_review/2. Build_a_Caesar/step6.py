# The str.maketrans() method takes two strings of equal length and returns a translation table that maps each character of the first string with the corresponding character of the second string. Each character in the translation table is stored as a Unicode ordinal, a number that uniquely identifies the character.

# create a translation table that maps the characters in alphabet to the characters in shifted_alphabet and assign it to a variable named translation_table.
alphabet = 'abcdefghijklmnopqrstuvwxyz'
shift = 5
print(alphabet)
shifted_alphabet = alphabet[shift:] + alphabet[:shift]
print(shifted_alphabet)
translation_table = str.maketrans(alphabet, shifted_alphabet)
print(translation_table)
david = alphabet.translate(translation_table)
print('i am david', david)