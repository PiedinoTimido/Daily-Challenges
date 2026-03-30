def wordle_guess(secret, guess):
    # initialize the variable
    count = 0
    #we know that the word is 5 letters soooo rage 5 :3
    for i in range(5):
        # if it is in the same spot
      if secret[i] == guess[i]:
        # count goes up!
        count += 1
    # return the count lol
    return count

print(wordle_guess("TREES", "TREES")) #and so it's correct!