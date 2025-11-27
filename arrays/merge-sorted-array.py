from typing import List

nums1 = [1,2,3,0,0,0]
nums2 = [2,5,6]
m=3
n=3

def merge( nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        
        write_ptr = m + n -1

        ptr1 = m-1
        ptr2= n-1

        while (ptr2 >=0):

            if (ptr1>=0 and nums1[ptr1] > nums2[ptr2]):
                nums1[write_ptr] = nums1[ptr1]
                ptr1-=1
            else:
                nums1[write_ptr]=nums2[ptr2]
                ptr2-=1
        
            write_ptr-=1

print(nums1)
merge(nums1,m,nums2,n)
print(nums1)