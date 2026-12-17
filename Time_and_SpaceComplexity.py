# Way 1: with No Extra Space but Slow Method
# def find_Duplicate(numbers):

#     # This Loop Within a Loop is a O(n^2) Complexity
#     for i in range(len(numbers)):
#         for j in range(len(numbers)):
#             if i != j and numbers[i] == numbers[j]:  # Here i and j are Index but the numbers[i] and [j] are the Actual Numbers.
#                 return True
#     return False

# numbers = [1,2,3,4,5,6,7,100,1]
# result = find_Duplicate(numbers)

# if result:
#     print("Duplicate Found.")
# else:
#     print("Not Found")



# Way 2: with Extra Space but Fast Method
def duplicates_fast_method(numbers):
    seen = set()  # Here Extra Space has been Taken 
    for num in numbers:
        if num in seen:
            return True
        seen.add(num)
    return False

numbers = [1,2,3,4,5,6,7,100,1]
result = duplicates_fast_method(numbers)

if result:
    print("Duplicate Found, with Fast Method")
else:
    print("Not Found")
