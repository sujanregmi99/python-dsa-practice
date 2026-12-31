# Problem: Extract Even Numbers
# Topic: Arrays / List Traversal
#
# Approach:
# 1. Create an empty list.
# 2. Traverse the original array.
# 3. Check if each number is divisible by 2.
# 4. Append even numbers to the new list.
#
# Time Complexity: O(n)
# Space Complexity: O(n)

arr = [5,12,15,18,2,88,77,99]
even = []
for i in arr:
    if i % 2 ==0:
        even.append(i)


print(even)