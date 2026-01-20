n = int(input("enter a number:")) # asking the user for and int 
        
for s in range(1,n+50): # using the for loop to genarate a number

    if n % 2 == 0: # using the if statement to check if the number is even or odd
        print(n, " is an even number")
        break
    else:
        print(n, " is an odd number")
        break  
