"""
Password Generator
Author: Waldemar Castro Velazquez
Description: A simple Python program that generates a random password
based on user-selected length.
"""
import random as r 

# Uppercase letters (A–Z) chr(i) converts an ASCII code to its character example 65-> A 
def upper_case():
    upper = [chr(i) for i in range(65, 91)]
    return r.choice(upper)

# Lowercase letters (a–z)
def lower_case():
    lower= [chr(i) for i in range(97, 123)]
    return r.choice(lower)

# Numbers (0–9)
def numbers():
    num = [str(i) for i in range(10)]
    return r.choice(num)

# Common symbols
def symbols():
    sym = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_',
           '=', '+', '[', ']', '{', '}', ';', ':', "'", '"', ',', '<',
           '>', '.', '/', '?', '|', '\\', '`', '~']
    return r.choice(sym)
#This will set the length of the password
def passw(length):
    password = ""

    for _ in range(length):
        password += r.choice(lower_case() + upper_case() + numbers() + symbols())
    return password
while True:
    l = input("Please select the length of you password (8 , 12, 16) or press x to quit: ")
    if l == "x":
        print("Good Bye !")
        break
    #This will handle any error and only let the user to pick one of the three options
    elif l in ["8", "12", "16"]:
        print(f"Your password is: {passw(int(l))}")
    else:
        print("Invalid option. Please try again.")


