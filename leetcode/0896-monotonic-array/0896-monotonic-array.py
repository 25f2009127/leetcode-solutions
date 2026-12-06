class Solution(object):
    def isMonotonic(self, nums):
        increasing = False
        decreasing = False
        for i in range(1,len(nums)):
            if nums[i-1] < nums[i]:
                increasing = True
            if nums[i-1] > nums[i]:
                decreasing = True
        if increasing and decreasing:
            return False
        else:
            return True

        """
        :type nums: List[int]
        :rtype: bool
        """
        