#Problem: Find If the array provided is sorted or not.


# Approach:
# 1. First initialized count and desc_count as 0 to keep track of
#    ascending and descending comparisons respectively.
# 2. Traversed the array from index 0 to len(arr)-2.
# 3. Compared each element with the next element in the array.
# 4. If the current element was smaller than or equal to the next element,
#    incremented count by 1.
# 5. If the current element was greater than the next element,
#    incremented desc_count by 1.
# 6. After completing the traversal, checked if count equals len(arr)-1
#    to determine whether the array is sorted in ascending order.
# 7. Similarly, checked if desc_count equals len(arr)-1 to determine
#    whether the array is sorted in descending order.
# 8. If neither condition was satisfied, printed that the array is not sorted.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


arr = [14,13,12,11,9]
#arr = [9,10,12,14,16]
count,desc_count = 0,0
for i in range(0,len(arr)-1):
    if arr[i]<=arr[i+1]:
        
        count+=1
    elif arr[i]>arr[i+1]:
        desc_count+=1
    
if count == len(arr)-1:
    print("Array in ascending order is sorted")

elif desc_count == len(arr)-1:
    print("Array in descending order is sorted")    
else:
    print("Not sorted.")