def cherry_blossoms(temps):
    if len(temps) < 5: #if temp is lower than 5
        return -1 #then it must be impossible, -1
    for i in range(4, len(temps)): #start at the 5th element (index 4)
        five_day = temps[i - 4: i + 1] #create a slice of the 5 most recent temperatures, and give me one slice!
        rolling_avg = sum(five_day) / 5 #some math
        if rolling_avg > 15: #if the average exceeds 15
            return i + 1 #return the current day number (index + 1)

    return -1 #if it doesn't return anything, then -1


print(cherry_blossoms([12, 14, 15, 16, 17, 11, 13]))

