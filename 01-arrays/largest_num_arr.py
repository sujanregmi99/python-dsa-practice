# Problem: Find the Largest Element in an Array
# Topic: Arrays

num = [2,3,11,53,22,46,1]

x= sorted(num) 

print(x[len(num)-1::])
#above method not recommended as it has time complexity of O(n log n)


#Using loop

#
# Approach:
# 1. First initialized i as 1 and max as the first element of the array.
# 2. Then compared each element of the array with max.
# 3. If the current element is greater than max, updated max with that element.
# 4. Repeated this process until the last element of the array.
# 5. Finally printed max, which contains the largest element.
#
# Time Complexity: O(n)
# Space Complexity: O(1)
i=1
max = num[0]
while i!=len(num):
    if num[i] > max:
        max = num[i]
    i+=1

print(max)