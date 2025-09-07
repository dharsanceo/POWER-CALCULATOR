base = int(input("Enter the base number: "))
exp = int(input("Enter the power: "))

result = 1

for i in range(exp):
    result = result * base


print("Answer is", result)
