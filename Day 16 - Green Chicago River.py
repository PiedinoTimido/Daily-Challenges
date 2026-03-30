def lucky_river(river, hours):
    new_river = list(river) #Create a list with only the river
    for i in range(len(river)): #for every place in the river
        if river[i] == "☘️": #if we found a clover, GOOD LUCK!
            for step in range(1, hours + 1): #spred for the specified numbers of hours (step)
                if i + step < len(river): #safety check if it is in the river boundaries
                    new_river[i + step] = "☘️"
    return new_river #and return!


print(lucky_river(['☘️', '💧', '💧', '💧', '💧', '☘️', '💧', '💧'], 3))
