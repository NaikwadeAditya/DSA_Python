# O(n) :- This indicates an Algorithm runs N number of Times 
def find_Marksheet(Marksheets, name):

    # This Loop Checks Each And Every Marksheet form the List 
    for Marksheet in Marksheets:
        if Marksheet == name:
            return True
        else:
            False

Marksheets = ["Aditya", "Dole", "Siddhu", "Shreyash", "Akshay"]
Name = "Ganesh"
result = find_Marksheet(Marksheets, Name)

if result:
    print("Marksheet Found")
else:
    print("Not Found")