#TableAndTriangle.py


"""This program prompts the user for two integers, a number of rows, and a number of columns.
The program will print a rectangle and trinagle of astericks."""


numrows = int(input("Enter number of rows:"))
numcolumns = int(input("Enter number of columns:"))



if numrows <= 1:
    print("Number of rows must be greater than 0.")
elif numcolumns <= 1:
    print("Number of columns must be greater than 0.")
elif numrows >= 80:
    print("Number of rows must be less than or equal to 80.")
elif numcolumns >= 80:
    print("Number of columns must be less than or equal to 80.")
                
else:                 
    print(f"The following rectangle has {numrows} rows and {numcolumns} columns.")
    
    for counter in range(numrows):    #counter = 0, 1, 2,..., rows -1
         for counter2 in range(numcolumns):   #counter = 0, 1, 2,...., columns -1
             print("*", end = "")    #prints row times 
         print()              
    
    print(f"The following triangle has {numrows} rows.")
    
    for counter in range(numrows): 
        for counter2 in range(numrows):  
            print("*", end = "")
        numrows -= 1
        print()
           