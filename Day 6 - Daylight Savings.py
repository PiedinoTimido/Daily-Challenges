def calculate_sleep_debt(planned, actual):
    total_debt = 0.0 #inizalize variable
    max_streak = 0 #inizalize variable x2
    current_streak = 0 #inizalize variable x3

    # Iterate through both lists simultaneously using zip, I HAVE STUDIED HAHAHAHAHAHA
    for p, a in zip(planned, actual):
        # Rule: Sleep debt only occurs if actual sleep is less than planned
        if a < p:
            daily_debt = p - a
            total_debt += daily_debt

            # Increment the current streak of consecutive debt days
            current_streak += 1
            # Update max_streak if the current one is longer
            if current_streak > max_streak:
                max_streak = current_streak
        else:
            # If actual sleep >= planned, the streak breaks and resets to zero
            current_streak = 0

    # Add the +1 hour for Daylight Savings Time as required by the challenge
    total_debt += 1.0

    return total_debt, max_streak

#TESTING
planned_sonny = [7.5, 8, 7.5, 8, 8.5, 8, 7.5]
actual_sonny = [5, 12, 6, 6, 9, 8, 6.5]

debt, streak = calculate_sleep_debt(planned_sonny, actual_sonny)
print(debt)
print(streak)
#sonny you are in big debt of 8 hours!