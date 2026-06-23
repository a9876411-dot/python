#build a unit converter that takes a number and converts it accross at least 4 types :km to miles , kg to lbs celsius to fahrienheit ,usd to inr (hardcode the rate ).accept type of conversion and value from user input:


def km_to_miles(km):
    return km * 0.621371   

def kg_to_lbs(kg):
    return kg * 2.20462    
def celsius_to_fahrenheit(c):# Formula: (°C × 9/5) + 32 = °F

def usd_to_inr(usd):
    return usd * 83.0      # Hardcoded rate: 1 USD = 83 INR

# Menu for user
print("Choose conversion type:")
print("1. Kilometer to Miles")
print("2. Kilogram to Pounds")
print("3. Celsius to Fahrenheit")
print("4. USD to INR")

choice = int(input("Enter choice (1-4): "))
value = float(input("Enter value to convert: "))

if choice == 1:
    print(f"{value} km = {km_to_miles(value):.2f} miles")
elif choice == 2:
    print(f"{value} kg = {kg_to_lbs(value):.2f} lbs")
elif choice == 3:
    print(f"{value} °C = {celsius_to_fahrenheit(value):.2f} °F")
elif choice == 4:
    print(f"{value} USD = {usd_to_inr(value):.2f} INR")
else:
    print("Invalid choice! Please select between 1-4.")
