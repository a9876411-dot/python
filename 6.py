user_input = input("Enter any value (int, float, bool, string): ")


if user_input.lower() in ("true", "false"):
    val = (user_input.lower() == "true")
    print("Detected Boolean:", val)
    print(" As Integer:", int(val))
    print(" As Float:", float(val))
    print("As String:", str(val))

# Check for Integer (allow negative numbers too)
elif user_input.lstrip('-').isdigit():
    val = int(user_input)
    print(" Detected Integer:", val)
    print("As Float:", float(val))
    print(" As String:", str(val))
    print(" As Boolean:", True if val == 1 else False if val == 0 else None)

# Check for Float (using try-except instead of replace)
else:
    try:
        val = float(user_input)
        print(" Detected Float:", val)
        print(" As Integer:", int(val))
        print("As String:", str(val))
        print(" As Boolean:", True if int(val) == 1 else False if int(val) == 0 else None)
    except ValueError:
        # Default case → String
        print("Detected String:", user_input)
        print(" As Integer: None")
        print(" As Float: None")
        print(" As Boolean: None")
    
