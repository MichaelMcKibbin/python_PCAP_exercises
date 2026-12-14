# LED digit arrays for 0-9
# each digit is displayed in a 3x5 grid, with 1s representing the segments that are on and 0s representing the segments that are off
led_digits = [("###", "# #", "# #", "# #", "###"),  # 0
              ("  #", "  #", "  #", "  #", "  #"),  # 1
                ("###", "  #", "###", "#  ", "###"),  # 2
                ("###", "  #", "###", "  #", "###"),  # 3
                ("# #", "# #", "###", "  #", "  #"),  # 4
                ("###", "#  ", "###", "  #", "###"),  # 5
                ("###", "#  ", "###", "# #", "###"),  # 6
                ("###", "  #", "  #", "  #", "  #"),  # 7
                ("###", "# #", "###", "# #", "###"),  # 8
                ("###", "# #", "###", "  #", "###")]  # 9


# Get input from the user
user_input = input("Enter a number: ")

# Check if the input is a valid number
if not user_input.isdigit():
    print("Invalid input. Please enter a valid number.")
else:
    # Convert the input string to a list of digits
    input_digits = [int(d) for d in user_input]
    # Display each digit using the LED digit arrays
    for row in range(5):
        for digit in input_digits:
            print(led_digits[digit][row], end=' ')
        print()  # New line after each row

