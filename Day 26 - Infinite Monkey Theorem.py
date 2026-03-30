def infinite_monkey(target, attempt):
    #for this lets make it at phases:
    #-------------SETUP-------------
    target_len = len(target)
    attempt_len = len(attempt)
    best_index = 0
    max_matches = -1
    best_raw_similarity = 0.0
    # ------------WINDOWS------------
    for i in range(attempt_len - target_len + 1):
        current_window = attempt[i: i + target_len]
    #------CHARACTER COMPERETION-----
        matches = 0
        for j in range(target_len):
            if current_window[j] == target[j]:
                matches += 1
    #----------UPDATE SCORE----------
        current_similarity = matches / target_len
        if matches > max_matches:
            max_matches = matches
            best_index = i
            best_raw_similarity = current_similarity
    #-----------THE THEOREM-----------
    if best_raw_similarity == 0:
        theoretical_attempts = None
    else:
        theoretical_attempts = round((1 / best_raw_similarity) ** target_len)
    #----------RETURN TO ME----------
    return {
        "best_index": best_index,
        "similarity": round(best_raw_similarity * 100, 2),
        "attempts": theoretical_attempts
    }
#this was tough but we did it yay!

print(infinite_monkey('hamlet', 'xxhamxetxxxx'))