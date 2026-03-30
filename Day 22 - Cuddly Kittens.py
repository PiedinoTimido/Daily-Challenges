def cuddly_kittens(kittens, limit):
  if not kittens: #if there aren't any kittens
    return 0 #0
  max_length = 0 #variable
  start = 0 #another one
  for end in range(len(kittens)): #the right boundary moves forward one by one
  #define the current subsection of kittens we are looking at
    current_group = kittens[start : end + 1]
  #if the gap between the biggest and smallest kitten is too large (> limit)
    while max(current_group) - min(current_group) > limit:
      start += 1 #add one to the start
      current_group = kittens[start : end + 1] #and update the group
    max_length = max(max_length, len(current_group)) #update max_length
  return max_length #and return|

print(cuddly_kittens([1, 3, 6, 7, 9], 3))