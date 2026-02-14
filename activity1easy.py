print("Half Pyramid Pattern of Stars (*):")
n = int(input("enter the number of rows: "))
#outer loop to handle number of rows
for i in range(1,n+1): 
  #inner loop to handle number of columns
    j=1
    while(j<=i):
      #display result
        print("* ", end="")
        j=j+1
    print()