a = [2,5,6,3,4,7,8,12,11,19,16]
found = False
n = (int(input("Which number are you searching for ")))
print(type(n))
for i in range(len(a)):
    if n == a[i]:
        print("We have found the number you are looking for")
        found = True
if found == False:
    print("We cannot find the number you are looking for")



