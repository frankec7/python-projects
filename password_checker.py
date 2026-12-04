#This project checks how strong a password is based of length, uppercase, lowercase, numbers, and symbols

password = input("Enter a password: ")
score = 0

if len(password) >= 8:
    score += 1
if len(password) >= 12:
    score += 1

has_upper = False
has_lower = False
has_number = False
has_symbol = False

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_number = True
    else:
        has_symbol = True

if has_upper:
    score += 1
if has_lower:
    score += 1
if has_number:
    score += 1
if has_symbol:
    score += 1

print("Score:", score, "out of 6")

if score <= 2:
    print("Weak password")
elif score <= 4:
    print("Ok password")
else:
    print("Strong password")
