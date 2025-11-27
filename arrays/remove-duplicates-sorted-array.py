from typing import List
nums=[1,1,2]

def removeDuplicates(nums: List[int]) -> int:
    k=1
    write=0
        
    for read in range(1,len(nums)):
        if(nums[read] != nums[write]): 
                write+=1
                nums[write]=nums[read]
                
                k+=1
    return k

print(removeDuplicates(nums))