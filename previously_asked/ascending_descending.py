"""
Given an integer array nums, 
determine whether the array is: ascending or descending

[1,2,3,4,5].  “Ascending,

[1,3,2,4,5]

[6,5,4,3,2,1] “descending”

[2,3,4,8,7,5] “unordered”
"""

nums = [2,3,4,8,7,5]

i = 0
j = 1
N = len(nums)
direction = None

while(j<N):
    if j==N-1:
        print(direction)
        break
  
    # ascending
    elif nums[i]<nums[j] and (direction == "Ascending" or direction is None):
        # Is the direction already established as something else?
        direction = "Ascending"

    # descending
    elif nums[i]>nums[j] and (direction == "Descending" or direction is None):
        direction = "Descending"
        
    else:
        direction = "Unordered"
        
    i+=1
    j+=1
    
    
    








