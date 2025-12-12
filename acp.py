# Mirrored Right-Angled Triangle

# Get number of rows from user
rows = int(input("Enter the number of rows: "))

# Loop through each row
for i in range(1, rows + 1):
    # Print spaces first
    print(" " * (rows - i), end="")
    # Then print stars
    print("*" * i)
