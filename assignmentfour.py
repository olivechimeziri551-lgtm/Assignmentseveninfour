import random

letters_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
letters_lower = "abcdefghijklmnopqrstuvwxyz"
number = "1234567890"
special = "`~!@#$%^&*()-_=+<>?"
combo = letters_upper + letters_lower + number + special

number_of_passwords = int(input("Enter the number of passwords needed: "))
password_length = int(input("Enter length of characters: "))

password = ""
for y in range(number_of_passwords):
    password = ""
    for x in range(password_length):
        password += random.choice(combo)
    
    print(password)
