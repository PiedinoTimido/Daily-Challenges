def pick_voucher(vouchers, delays, max_wait):
    best_index = -1 #best index none for now
    max_ratio = -1.0 #max ratio too

    for i in range(len(vouchers)): #for every voucher
        if delays[i] <= max_wait: #if the delY is smaller or equal to the max wait
            current_ratio = vouchers[i] / delays[i] #current ratio = to voucher i / delay i
            if current_ratio > max_ratio: #if current ratio is higher than the max ratio
                max_ratio = current_ratio #the max ratio is the current ratio
                best_index = i #and the best index is i
    return best_index #and return

print(pick_voucher([50, 120, 20], [2, 4, 1], 3)) #so test and it's correct