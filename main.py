# Write a function check_number(n) that checks whether a number is positive, negative, or zero

def check_number(n):
    if n>0:
        print("positive")
    elif n<0:
        print("Negative")
    elif n==0:
        print("Zero")
number=int(input("Enter your number: "))
check_number(number)