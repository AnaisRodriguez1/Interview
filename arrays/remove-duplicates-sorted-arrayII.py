from typing import List
nums=[1,1,1,2,2,3]

def removeDuplicates(nums: List[int]) -> int:

    if(len(nums) <=2):
        return len(nums)
    
    write=2  

    for read in range(2,len(nums)):
        if(nums[read]!=nums[write-2]):
            nums[write]=nums[read]
            write+=1
             
    return nums

def removeDuplicatesMorePythonic(nums: List[int]) -> int:
    k = 0
    for x in a:
        if k < 2 or x != a[k-2]:
            a[k] = x
            k += 1
    return k

print(removeDuplicates(nums))