class Solution(object):
    def maxProduct(self, nums):
        max_product = nums[0]
        min_product=nums[0]
        answer = nums[0]
        for i in range(1,len(nums)):
            a = nums[i]
            b = max_product * nums[i]
            c = min_product * nums[i]
            
            new_max = max(a,b,c)
            new_min = min(a,b,c)
            max_product = new_max
            min_product = new_min
            answer = max(answer,new_max)
        return answer

        """
        :type nums: List[int]
        :rtype: int
        """
        