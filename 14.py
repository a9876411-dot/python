14. #Build a password validator using conditions. A valid password must be: at least 8 characters, contain at least one uppercase letter, one digit, and one special character. Print exactly which conditions are failing, not just "invalid".
password = input("Enter your password: ")

errors = []

# Define character sets manually
capital_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
small_letters   = "abcdefghijklmnopqrstuvwxyz"
digits          = "0123456789"
special_chars   = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

# Condition 1: Length
if len(password) < 8:
    errors.append("Password must be at least 8 characters long.")

# Condition 2: Uppercase
if not any(ch in capital_letters for ch in password):
    errors.append("Password must contain at least one uppercase letter.")

# Condition 3: Digit
if not any(ch in digits for ch in password):
    errors.append("Password must contain at least one digit.")

# Condition 4: Special character
if not any(ch in special_chars for ch in password):
    errors.append("Password must contain at least one special character.")


if errors:
    print("Invalid password. Issues found:")
    for err in errors:
        print("-", err)
else:
    print("Password is valid ")