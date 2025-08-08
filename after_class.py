n = int(input("enter number of rows: "))
count = n-1
for i in range(0,n):

    for j in range(0, n):
        if j<count:
            print("  ", end = "")
        else:
            print("  * ", end = "")

    print("\n")
    count = count - 1


'''
this was said to be the after class activity during the class
but the project thing says that it is about armstrong number...
T_T
'''