def find_missing_colors(grid): #Colors may dont appear here!
    all_colors = ["🟥", "🟧", "🟨", "🟩", "🟦", "🟪", "🟫"] #Inalize the list of all the colors

    #Create list of present color
    present_colors = []
    for row in grid: #for row in grid
        for cell in row: #and cell in row
            present_colors.append(cell) #add the color in the list

    #Create list of missing color
    missing = []
    for color in all_colors: #for color in all colors
        if color not in present_colors: #if color isn't in present colors
            missing.append(color) #add that to the missing list

    return missing #and print that list!


print(find_missing_colors([["🟥", "🟧", "🟨", "🟩", "🟦", "🟪", "🟥"],
                           ["🟨", "🟩", "🟦", "🟪", "🟥", "🟧", "🟨"],
                           ["🟦", "🟥", "🟧", "🟨", "🟩", "🟪", "🟦"],
                           ["🟩", "🟦", "🟪", "🟥", "🟧", "🟨", "🟩"],
                           ["🟧", "🟨", "🟩", "🟦", "🟪", "🟥", "🟧"],
                           ["🟪", "🟧", "🟨", "🟩", "🟦", "🟥", "🟪"],
                           ["🟥", "🟦", "🟩", "🟪", "🟨", "🟧", "🟦"]]))