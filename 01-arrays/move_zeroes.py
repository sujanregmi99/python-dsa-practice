# Problem: Move Zeroes
# Topic: Arrays
#
# Approach 1: Using a new list
# 1. First initialized an empty list arr_nz to store non-zero elements.
# 2. Traversed the original array using a for loop.
# 3. Checked whether the current element was greater than 0.
# 4. If it was non-zero, appended it to arr_nz.
# 5. Counted the number of zeroes in the original array.
# 6. Added the required number of zeroes at the end of arr_nz.
# 7. Finally printed the updated array.
#
# Time Complexity: O(n)
# Space Complexity: O(n)

arr = [0, 2, 2, 0, 5, 0, 5]
arr_nz = []
count =0 
for i in range(0,len(arr)):
    if arr[i]>0:
        arr_nz.append(arr[i])
    else:
        count+=1
for i in range(0, count):
    arr_nz.append(0)

print(arr_nz)