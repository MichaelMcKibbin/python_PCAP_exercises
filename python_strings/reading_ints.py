def read_int(prompt, min, max):
    while True:
        try:
            value = int(input(prompt))
            if min <= value <= max:
                return value
            else:
                print(f"Error: Please enter a number between {min} and {max}.")
        except ValueError:
            print("Error: Invalid input. Please enter an integer.")


v = read_int("Enter a number from -10 to 10: ", -10, 10)

print("The number is:", v)
print(ord('c')-(ord('a')))