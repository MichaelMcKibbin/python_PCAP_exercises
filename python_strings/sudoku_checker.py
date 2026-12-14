# Sudoku is a number-placing puzzle played on a 9x9 board.
# The player has to fill the board in a very specific way:
# each row of the board must contain all digits from 1 to 9 (the order doesn't matter)
# each column of the board must contain all digits from 1 to 9 (again, the order doesn't matter)
# each of the nine 3x3 "tiles" (we will name them "sub-squares") of the table must contain all digits from 1 to 9.
# Read 9 rows of the Sudoku, each containing 9 digits (check carefully if the data entered are valid)
# outputs Yes if the Sudoku is valid, and No otherwise.

# get input from user
sudoku = []
for i in range(9):
    row = input(f"Enter row {i + 1} (9 digits): ")
    while len(row) != 9 or not row.isdigit():
        print("Invalid input. Please enter exactly 9 digits.")
        row = input(f"Enter row {i + 1} (9 digits): ")
    sudoku.append([int(digit) for digit in row])

# check if the Sudoku is valid
def is_valid_sudoku(sudoku):
    # Check rows
    for row in sudoku:
        if sorted(row) != list(range(1, 10)):
            return False

    # Check columns
    for col in range(9):
        if sorted(sudoku[row][col] for row in range(9)) != list(range(1, 10)):
            return False

    # Check 3x3 sub-squares
    for box_row in range(3):
        for box_col in range(3):
            sub_square = []
            for i in range(3):
                for j in range(3):
                    sub_square.append(sudoku[box_row * 3 + i][box_col * 3 + j])
            if sorted(sub_square) != list(range(1, 10)):
                return False

    return True

# Check if the Sudoku is valid and print the result
if is_valid_sudoku(sudoku):
    print("Yes")
else:
    print("No")