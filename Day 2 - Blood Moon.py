def blood_moon(time):
    hours, minutes = map(int, time.split(":")) #separete the string when there is :, converts in normal numbers, and it gives it to hours and minutes
    total_minutes = hours * 60 + minutes #let's do it in minutes

    results = [] #inalize the list of result
    interval = 168 #Add the interval variable
    for _ in range(3): #rage 3 because we need 3 results, We use _ because a variable there is useless
        total_minutes += interval #add to the total minutes the interval

        current_total = total_minutes % 1440 #the total is divided by 1440, but we need the rest

        h = current_total // 60 #hours in minutes
        m = current_total % 60 # minutes in seconds

        results.append(f"{h:02d}:{m:02d}") #so add that to the list, formatting that in HH:MM

    return results #return


print(blood_moon("22:30")) #test