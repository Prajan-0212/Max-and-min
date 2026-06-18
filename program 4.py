
n = int(input("Enter number of elements in array: "))

arr = []
for i in range(n):
    num = int(input(f"Enter element {i+1}: "))
    arr.append(num)
print("\nChoose sorting order:")
print("1 -> Ascending order (Min to Max)")
print("2 -> Descending order (Max to Min)")

choice = int(input("Enter your choice: "))

if choice == 1:
    arr.sort()
    print("\nArray in ascending order:", arr)

elif choice == 2:
    arr.sort(reverse=True)
    print("\nArray in descending order:", arr)

else:
    print("\nInvalid choice! Please enter 1 or 2.")