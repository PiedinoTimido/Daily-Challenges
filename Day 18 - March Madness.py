def upset_probability(matchups):
  probabilities = [] #inalize the list
  for game in matchups:
    # game[1] is the rank of the first team (the favorite)
    # game[3] is the rank of the second team (the underdog)
    higher_seed = game[1]
    lower_seed = game[3]
    prob = higher_seed / (higher_seed + lower_seed) #calculate probabilities
    probabilities.append(round(prob, 2))  #and add that to the list rounded to 2
  return probabilities

print(upset_probability([
  ["Duke", 1, "Siena", 16],
  ["Ohio State", 8, "TCU", 9]
]))