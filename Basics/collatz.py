def collatz(number):
    if number%2==0:
        print(str(number//2))

    elif number%2==1:
        print(str(3*number+1))


print("Enter a number of times to call the function: ")
number=int(input())
while number>0:
    collatz(number)
    number=number-1

    
