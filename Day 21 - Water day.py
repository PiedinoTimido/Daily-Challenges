def leaky_pipe(volume, leak, hours, threshold):
  current_volume = float(volume) #a new variable
  for h in range(hours): #for every hour
    current_volume = current_volume * (1 - leak / 100) #the volume become a new value (math ahh moment)
    if current_volume < threshold: #if current volume is higher than the threshold
      return -1 #return -1
  return round(current_volume, 2) #else return the current volumed rounded by 2

print(leaky_pipe(1000, 5, 3, 100))