def longest_streak(progress):
    max_streak = 0  # inizialize the max streak
    current_streak = 0  # and the current one
    for day in progress:  # so for every day in progress
        if day == '✅':  # if i did it
            current_streak += 1  # add a point to the streak
            if current_streak > max_streak:  # and if the current one is higher then the max one
                max_streak = current_streak  # the new max is the current one
        else:  # but if we fail
            current_streak = 0  # return to 0 :(
    return max_streak


print(longest_streak(['✅', '✅', '✅', '✅', '✅', '✅', '❌']))
