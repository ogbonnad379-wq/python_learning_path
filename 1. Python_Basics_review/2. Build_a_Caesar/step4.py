# The shifted alphabet starts at the letter f because shift has the value 5. But now the first five letters of the alphabet – a, b, c, d and e – are missing from the shifted alphabet, so you'll need to add them at the end of the shifted alphabet.
#The + operator is used to combine two or more strings together in a process called concatenation.

# Use the slicing syntax to extract the missing first portion of alphabet and concatenate it to alphabet[shift:].

alphabet = 'abcdefghijklmnopqrstuvwxyz'
shift = 5
shifted_alphabet = alphabet[shift:] + alphabet[:shift]