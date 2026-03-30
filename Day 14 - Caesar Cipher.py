def decode_message(message, shift):
    decoded_message = "" #inizialize the variable

    for char in message: #for char in message
        if char == " ": #if char is empty...
            decoded_message += " " #add a space

        else:
            char_index = ord(char) - ord("a") #else convert the letter in a number
            new_index = (char_index - shift) % 26 # so the number become a new one
            decoded_message += chr(new_index + ord("a")) #and reconvert into letters
    return decoded_message


print(decode_message("ai wlsyph womt kcq gpeww", 4))
