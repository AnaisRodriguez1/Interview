from typing import List
nums=[1,2,3,4,5,6,7]

def rotate( nums: List[int], k: int) -> None:
    nums1 = nums[:-k]
    nums2 = nums[-k:]

    nums[:] = nums2 + nums1
    print(nums1,nums2,nums)

rotate(nums,3)