# First list of odd numbers
odd_list1 = [int(x) for x in input("Enter odd numbers for list 1 separated by spaces: ").split()]

# Second list of odd numbers
odd_list2 = [int(x) for x in input("Enter odd numbers for list 2 separated by spaces: ").split()]

print("List 1:", odd_list1)
print("List 2:", odd_list2)

fruits = input("Enter fruit names separated by spaces: ").split()

uppercase_fruits = [fruit.upper() for fruit in fruits]

print("Uppercase fruits:", uppercase_fruits)