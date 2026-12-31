#Problem: Reversing Array
# 1. Slicing (s[::-1])
# Approach:
# 1. Start from the end of the string and step backwards by -1.
# 2. Create a new reversed string in one step.
# Time Complexity: O(n)
# Space Complexity: O(n)

# 2. Built-in reverse (list + .reverse() + join)
# Approach:
# 1. Convert the string into a list so its items can be changed.
# 2. Call .reverse() to flip the list in place.
# 3. Join the characters back together into a string.
# Time Complexity: O(n)
# Space Complexity: O(n)


#Using Slicing

s = "abcdefgh"
''' 
def rev(s):
  
    x = s[::-1]
    print(f"Reverse of {s} is : {x}")


rev(s)
'''

# InBuilt Function:
def rev2(s):
    
    a =list(s)
    a.reverse()
    
    return "".join(a)


print(rev2(s))