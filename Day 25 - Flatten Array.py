#This is for sonny :3
def flatten(list):
    result = [] #new variable!
    for item in list: #for every item in a list
        if type(item) == type([]): #if the type is an array, harray!
            result.extend(flatten(item)) #FLAT THAT IMMIDIATLY
        else:
            result.append(item) #else add that to the result
    return result #RETURN


print(flatten([1, [2, 3], 4, 5]))
