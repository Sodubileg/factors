#to find factors of user input

#Goes from 1 to number and checks if i divide  the number. if yes, it is a factor
def print_factors(number):
    print("the factor of ", number,"are:")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)

#taking input from the user 
number = int(input("enter your number to find it`s factors:"))

#calling our function 
print_factors(number)