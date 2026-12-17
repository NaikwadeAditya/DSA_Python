# O(logn) :- this Indicates an Algorithm is Spliting into Middle Part to Get the Target OutPut
def find_names(names, target):
    left = 0
    right = len(names) - 1   # Indicates the End of the List

    # A Loop for Checking Continously the Target By Spliting the list into Middle term
    while left <= right:
        middle = (left + right) // 2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle + 1

    return -1

names = ["Aditya", "Dole", "Akshay", "Shreyash", "Sujit"]
Target_Value = "Shreyash"
result = find_names(names, Target_Value)

if(result != -1):
    print("Name Found", result)
else:
    print("Not Found")
        