# O(2n) :- This Takes Two Loops with Both Running N Times.

def find_min_max(arr):
    # First Loop for N times
    minimum = arr[0]
    for num in arr:
        if num < minimum:
            minimum = num

    # Second Loop for N times
    maximum = arr[0]
    for num in arr:
        if num > maximum:
            maximum = num

    return minimum, maximum

arr = [100,99,10,1,0]
min_num, max_num = find_min_max(arr)

print(f"Minimum: {min_num}, Maximum: {max_num}")