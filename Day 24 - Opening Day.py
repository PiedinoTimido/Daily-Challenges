def streak_counter(games):
    max_streak = 0 #new variable
    current_streak = 0 #another one

    for result in games: #for result in every game
        if result == "W": #if result is "W" (win)
            current_streak += 1
            #add to the streak a point
            if current_streak > max_streak: #if the current streak is higher than the max one
                max_streak = current_streak #then the max is the current one!
        elif result == "L": #but if the result is "L" (LOSER, TAKE THE L!)
            #reset
            current_streak = 0
        #if it is a rainout then... we do nothing!

    return max_streak


print(streak_counter(["W", "W", "R", "W", "W", "L", "W"]))