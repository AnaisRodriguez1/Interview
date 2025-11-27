from typing import List

nums = [2,2,1,1,1,2,2,1,1,1,1]

def majorityElement( nums: List[int]) -> int:
        seen = {}

        for index, num in enumerate(nums):
            if num in seen:
                seen[num] +=1
            else:
                seen[num]=1
            
            if seen[num] > (len(nums) /2):
                return num
            
print(majorityElement(nums))