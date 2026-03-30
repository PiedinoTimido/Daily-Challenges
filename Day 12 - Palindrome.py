def check_palindrome(sequence):
    clean_sequence = sequence.lower().replace(" ", "") #so, clean the sequence
    reverse_sequence = clean_sequence[::-1] #reverse it
    return clean_sequence == reverse_sequence #and return if it is true or false


print(check_palindrome("11 11"))
