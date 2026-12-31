# Problem: Cumulative Sum of 1D Array
# Topic: Arrays
#
# Approach:
# 1. First initialized i as 0 for traversing array until it equals len(A)
# 2. Then sum+=A[i] will add the sum value with the array[index], hence sum = 0+1=1 in first iteration
# 3. Following this pattern until it reaches the last index of array and finally printing the cumulative sum.  
# Time Complexity: O(n)
# Space Complexity: O(n)

A = [1,4,5,6,7,9] #1+4+5+6+7+9=32

i=0
sum =0
while i!=len(A):
    sum+=A[i]
    i+=1


print(sum) #output = 32