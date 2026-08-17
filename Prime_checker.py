#To set a number to be checked
#num = 7

#To take input from the user
num = int(input("Enter a number: "))

if num ==1:
    print(num, "is not a prime number")
elif num > 1: #check for factors
    for i in range(2, num):
        if (num % i) == 0: #This checks if i divides num evenly (remainder = 0). If it does, then num has a factor and is not prime. The loop tests all potential divisors from 2 to num-1 to determine primality.
            print(num, "is not a prime number")
            print(i, "times", num//i, "is", num)
            break
    else:
        print(num, "is a prime number")

#if input is less than or equal to 1, it is not prime
else:
    print(num, "is not a prime number")