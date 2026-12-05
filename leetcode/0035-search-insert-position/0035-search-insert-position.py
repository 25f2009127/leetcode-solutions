class Solution(object):
    def searchInsert(self, nums, target):
        if target in nums:
            return nums.index(target)
        else:
            i = 0
            while i < len(nums):
                if nums[i] > target:
                    return i
                i += 1
            return len(nums)

            
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        