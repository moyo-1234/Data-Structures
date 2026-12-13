# num = 0

# def factorial(num):
#     if num <= 0:
#         return num
#     return num * factorial(num-1) 


# print(factorial(num))

#  Create a recursive function that counts down from a number to 0, then prints "Blast off!".
# Function Name: countdown
# Logic  Hint (Give if needed):
# Base Case: If n <= 0, print "Blast off!" and return.
# Recursive Step: Print n, then return countdown(n - 1).
# Goal: Call countdown(5) and see the numbers 5, 4, 3, 2, 1 printed vertically.

# count = 0

# def countdown(count):
#     if count <= 0:
#         print("Blast Off!!")
#         return
#     print(count)
#     return countdown(count-1)


# countdown(5)


start = 1

def counting(start):
    if start >= 11:
        print("You finished counting!!")
        return
    print(start)
    return counting(start+1)

counting(start)
    

    