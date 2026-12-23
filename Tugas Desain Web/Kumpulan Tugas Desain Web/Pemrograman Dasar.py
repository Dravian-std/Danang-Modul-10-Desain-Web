import copy

a = [1,2,3,4,5]
b = copy.deepcopy(a)

print("Arrray a:", a)
print("Arrray b:", a)
a[1] = 5

print("Arrray a:", a)
print("Array")