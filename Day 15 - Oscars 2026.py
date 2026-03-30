def oscar_pool(predictions):
  winners = ["One Battle After Another", "Michael B. Jordan", "Jessie Buckley", "Paul Thomas Anderson"]

  # Initialize tracking variables
  max_score = -1  # The highest score found so far (starts at -1 to ensure the first person's score is recorded)
  winner_name = ""  # Will store the name of the current leader
  is_tie = False  # A flag that turns True if two or more people share the top score

  for friend_data in predictions:
    name = friend_data[0]  # Extracts the friend's name (the first element in their list)
    friends_pred = friend_data[1:]  # Extracts everything else (their actual guesses)
    score = 0  # Resets the score counter for each friend

    # Loop to compare each guess with the actual winner at the same position
    for i in range(len(winners)):
      if friends_pred[i] == winners[i]:
        score += 1  # Award a point for a correct match

    # Logic for finding the winner
    if score > max_score:
      max_score = score  # We found a new "best" score
      winner_name = name  # This person is now the sole leader
      is_tie = False  # Since they beat the previous high, it's no longer a tie

    # If this person's score matches the current best
    elif score == max_score:
      is_tie = True  # We now have a stalemate between at least two people

  # Final result: return "Tie" if the flag is True, otherwise return the winner's name
  return "Tie" if is_tie == True else winner_name

print(oscar_pool([
  ["Kalshi", "One Battle After Another", "Michael B. Jordan", "Jessie Buckley", "Paul Thomas Anderson"],
  ["Polymarket", "One Battle After Another", "Michael B. Jordan", "Jessie Buckley", "Paul Thomas Anderson"]
])) #test