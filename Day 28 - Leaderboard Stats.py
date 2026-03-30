def average_time(total, completed):
    time = total.split(":") #this is easy, first of all, divide the time that splits in 3 values
    hours = int(time[0]) #hours is the first value of the list (0)
    minutes = int(time[1]) #minutes is the second one (1)
    seconds = int(time[2]) #and second is the last one (2)
    seconds_totals = (hours * 3600) + (minutes * 60) + seconds #so math
    average = round(seconds_totals / completed) #some other math
    return average #and we are done!


print(average_time("1:41:29", 26))
