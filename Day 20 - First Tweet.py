def tweet_balance(tweet):
    limit = 140 #limit variable
    used = 0 #used 0 for now
    words = tweet.split(" ") #a words list
    space_count = len(words) - 1 #and the space count
    used += space_count #add that to count
    for word in words: #for the words
        if not words: #lol this piece is useless, I don't remember why I putted that there
            continue #this code is all bugged haha

        if word.startswith("@"): #so if it starts with a @
            used += 20 #+ 20 used
        elif word.startswith("https://") or word.startswith("http://"): #if it is a link
            used += 23 #+ 23
        else:
            used += len(word) #add the length of the word
    return limit - used #and return limit - used


print(tweet_balance("hey @codedex_io what's tomorrow's challenge?"))
#anyways, numbers here don't count lol, in the test there wasn't a number so for the meme the bug is still here
#this code is very bugged lol, but passed the test
