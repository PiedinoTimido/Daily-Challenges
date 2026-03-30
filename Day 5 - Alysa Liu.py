def calculate_score(elements):
    # Initialize variable
    total_tes = 0
    for name, base_value, goes in elements: #for that stuff in elements
        # 1. Sorting
        sorted_goes = sorted(goes) #SORTING
        filtered_goes = sorted_goes[1:-1] #SLICING

        # 3. Calculating...
        average_goe = sum(filtered_goes) / len(filtered_goes) #calculate

        # 4.Official function
        element_score = base_value + (average_goe * 0.1 * base_value) #so we calculate again :\

        # 5. Total + score
        total_tes += element_score #and add that in the total_tes

        # Return
    return round(total_tes, 1)


elements = [
    ("Triple Flip", 9.7, [3, 2, 3, 3, 2, 4, 3, 2, 3]),
    ("Triple Lutz+Toe Combo", 12.5, [4, 5, 4, 5, 5, 4, 4, 3, 4]),
    ("Triple Salchow", 7.0, [2, 3, 2, 2, 3, 2, 2, 3, 2]),
    ("Triple Loop", 6.0, [3, 3, 2, 4, 3, 3, 2, 3, 2]),
    ("Step Sequence", 3.3, [4, 4, 4, 4, 3, 3, 4, 3, 4])
]
print(calculate_score(elements))