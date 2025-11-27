from typing import List

nums = [2,3,1,1,4]
nums2=[3,2,1,0,4]

def canJump(nums: List[int]) -> bool:
    gas = 0
    
    for salto in nums:
        if gas < 0:
            return False

        gas = max(gas, salto)
        gas -= 1
    return True        

print(canJump(nums))