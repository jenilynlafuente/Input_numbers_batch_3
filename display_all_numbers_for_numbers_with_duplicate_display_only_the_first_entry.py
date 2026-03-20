numbers = []
unique_numbers = []

for i in range(10):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
    if num not in unique_numbers:
        unique_numbers.append(num)

for num in unique_numbers:
    print(num)