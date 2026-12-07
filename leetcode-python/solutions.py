"""
LeetCode Python Solutions
Log of verified algorithmic solutions with time and space complexity notes.
"""

# 27. Remove Element | O(n) time, O(1) space
class Solution27:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        for j in range(len(nums)):
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
        return i