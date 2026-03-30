def earthquake_anomaly(readings):
    if not readings: #if the list is empty, return an empty list
        return []

    sorted_readings = sorted(readings)#sort numbers from smallest to largest
    n = len(sorted_readings)
    mid = n // 2 #find the mid one :3

    if n % 2 == 0:
        #if even, average the two middle numbers
        median = (sorted_readings[mid - 1] + sorted_readings[mid]) / 2
    else:
        #else, ust add that to the median
        median = sorted_readings[mid]

    threshold = median * 1.5 #find the threshold with MATHHHHH AHAHHAHAH
    suspicious_indices = [] #and a new list
    for i in range(len(readings)): #for every reading
        if readings[i] > threshold: #if the reading is higher than the threshold
            suspicious_indices.append(i) #add that to the list
    return suspicious_indices #return!


print(earthquake_anomaly([3.0, 7.5, 2.8, 8.1, 3.2, 2.9]))