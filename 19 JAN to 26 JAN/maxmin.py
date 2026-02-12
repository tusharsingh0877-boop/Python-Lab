#program 12 Given an array arr[]. Your task is to find the minimum and maximum elements in the array.

integer = [4, 7, 1, 9, 3]  

maximum = integer[0]
minimum = integer[0]

for num in integer:
    if num < minimum:
        minimum = num
    if num > maximum:
        maximum = num

print("minimum value:", minimum)
print("maximum value:", maximum)
