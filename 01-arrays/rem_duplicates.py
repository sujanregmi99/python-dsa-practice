# Problem: Remove Duplicates from a Sorted Array
# Topic: Arrays

arr = [1, 1, 2, 2, 3, 4, 4, 5]

# Approach 1: Using a new list
# 1. First initialized an empty list u_arr to store unique elements.
# 2. Traversed the original array using a for loop.
# 3. Checked whether the current element already exists in u_arr.
# 4. If the element was not present, appended it to u_arr.
# 5. Finally printed the new array containing only unique elements.
#
# Time Complexity: O(n^2)
# Space Complexity: O(n)

u_arr = []

for i in arr:
    if i not in u_arr:
        u_arr.append(i)

print(f"After removing duplicates, final array is: {u_arr}")

#set method:
# Approach 2: Using the set data structure
# 1. First converted the original array into a set.
# 2. Since sets store only unique elements, duplicate values were removed.
# 3. Converted the set back into a list.
# 4. Finally printed the array containing unique elements.
#
# Time Complexity: O(n) average
# Space Complexity: O(n)

a = list(set(arr))



print(f"Using set method, array without duplicate: {a}")