#Problem: Find the Second largest element in the array
# Topic: Arrays (implemented using a Python list)
#
# Approach:
# 1. First loop finds the largest element (max) by comparing every item against num[0].
# 2. Second loop scans for the largest element (sec_max) that is not equal to max.
# 3. If no distinct second-largest element exists (e.g., all elements are equal), print a message; otherwise print sec_max.
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#Can use the sorting and slicing as in the largest_num_arr, because of its time complexity, I am using loop.
#num = [2,3,11,53,22,46,1]



num = [5, 5, 5, 5]
i=1
j=0
max = num[0]
while i!=len(num):
    if num[i] > max :
        max = num[i]
    
    i+=1



sec_max = None
while j!=len(num):
    if num[j]!=max:
        if sec_max is None or num[j]>sec_max:
            sec_max = num[j]
        
    j+=1

if sec_max is None:
    print("No second-largest distinct element provided.")
else:
    print(sec_max)