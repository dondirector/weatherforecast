print("multiplication table ")

# Get input
num = int(input("Enter a number: "))
limit = int(input("How far should I go? "))

print(Here’s the table for {num}:\n")

# Generate table
for i in range(1, limit + 1):
    print("{num} x {i} = {num * i}")

print("All done! ")