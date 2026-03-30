def calculate_descent(altitude):
    # layers ahhh
    layers = [
        (700, 10000, 2000),  # Exosphere
        (85, 700, 500),  # Thermosphere
        (50, 85, 200),  # Mesosphere
        (12, 50, 75),  # Stratosphere
        (0, 12, 20),  # Troposphere
    ]

    total_time = 0.0 #variables
    current_alt = altitude #another one

    for low, high, speed in layers:
        if current_alt > low:
            # calculate!
            # it can't be higher than the last one
            top_of_segment = min(current_alt, high)
            distance_km = top_of_segment - low

            # (km -> m) / speed
            segment_time = (distance_km * 1000) / speed
            total_time += segment_time #add that to the total

            current_alt = low

    return round(total_time, 1)


# Test
print(calculate_descent(200))