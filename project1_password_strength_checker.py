password = input("Enter your password: ")

has_upper = any(char.isupper() for char in password)
has_digit = any(char.isdigit() for char in password)
has_symbol = any(not char.isalnum() for char in password)

if len(password) < 8:
    print("Password strength: Weak")
elif has_upper and has_digit and has_symbol:
    print("Password strength: Strong")
else:
    print("Password strength: Medium")
