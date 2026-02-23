rows = int(input("Enter number of rows: "))   # input rows
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")   # print numbers in same line
    
    print()   # move to next line after each row