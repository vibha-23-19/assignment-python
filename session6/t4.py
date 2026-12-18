# TASK 4.
#<p>Write 'fest_banner.py' that asks for a number of rows between 1 and 8 and uses while loops only to print 
#a right-angled star triangle, followed by an inverted star triangle with the same number of rows. Test with 4 rows and
#paste both triangles as a comment at the end of the file. Hint: `print("*", end="")` stays on the same line; 
#a plain `print()` moves to the next line.</p>

row =(int(input("Enter a row between (1-8) : ")))

#right - angled star triangle 
i = 1
while i <= row:
    j=1
    while j <= i :
        print("*", end = " ")
        j=j+1
    print()
    i=i+1

# inverted star triangle

i = row
while i >= 1:
    j=1
    while j <= i :
        print("*",end= " ")
        j=j+1
    print()
    i=i-1

    # output for 4 row right -angled and inverted star triangle

    #     * 
    #     * * 
    #     * * * 
    #     * * * * 
    #     * * * * 
    #     * * * 
    #     * * 
    #     * 
