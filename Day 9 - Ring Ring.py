#from here I started YouTube
def find_unique_words(transcript):
  text = transcript.lower() #so put the text lowercase

  for char in "!?.,:;": #if there are any symbols
    text = text.replace(char, "") #replace with nothing

  word_list = text.split() #then list all the words with text.split

  unique_words = set(word_list) #and then use set to delete the copies

  return len(unique_words) #and return

print(find_unique_words("Hello Neil and Buzz, I am talking to you by telephone from the Oval Room at the White House, and this certainly has to be the most historic telephone call ever made."))