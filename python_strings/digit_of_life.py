# Digit of Life calculator
def digit_of_life(birthdate):
    # Remove any non-digit characters from the birthdate
    digits = [int(char) for char in birthdate if char.isdigit()]
    # Calculate the sum of the digits
    total = sum(digits)
    # Reduce the total to a single digit
    while total > 9:
        total = sum(int(char) for char in str(total))
    return total

# Get user input
birthdate = input("Enter your birthdate (YYYY-MM-DD): ")
# Calculate and display the Digit of Life
print("Your Digit of Life is:", digit_of_life(birthdate))