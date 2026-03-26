a = list(map(int, input("Enter first sorted array: ").split()))
b = list(map(int, input("Enter second sorted array: ").split()))
union = sorted(set(a) | set(b))
print("Union:", union)