n = int(input("Enter how many numbers you want to add: "))

total = 0

for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    total += num

print(f"The sum of {n} numbers is: {total}")