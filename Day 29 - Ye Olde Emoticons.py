def emoticons_mood(message):
  score = 0 #Inizialize score

  happy = [":)", ":p", "XD", ":3", "<3", "\m/"] #LIST OF HAPPY :D
  sad = [":(", ":'(", "t(-.-t)"] #list of sad :(

  for emoticon in happy: #for every emoticon in happy
    score += message.count(emoticon) #add to the score if there is one more

  for emoticon in sad: #for emoticon in sad
    score -= message.count(emoticon) #remove to the score if there is one more

  return score #RETURN TO ME NOWWWWW

print(emoticons_mood("dancing with friends at the club! XD come thru <3 <3"))