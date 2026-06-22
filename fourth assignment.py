# Function to print multiplication tables and patterns
def print_pattern_table(n):

    print("MULTIPLICATION TABLES FROM 1 TO", n)
    print("====================================")

    # Multiplication tables
    for number in range(1, n + 1):

        print("\nTable for", number)

        for i in range(1, 13):

            result = number * i

            # Highlight multiples of 3, 5, or 7
            if result % 3 == 0 or result % 5 == 0 or result % 7 == 0:
                print(number, "x", i, "=", result, "*")
            else:
                print(number, "x", i, "=", result)

    # Visual Pattern
    print("\n====================================")
    print("TRIANGLE PATTERN")
    

    for row in range(1, n + 1):

        for col in range(row):
            print("*", end=" ")

        print()


# Main Code

print_pattern_table(10)

print("\n\n")

print_pattern_table(15)