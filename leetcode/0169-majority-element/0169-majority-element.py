class Solution(object):
    def majorityElement(self, nums):
        total = len(nums)//2
        dic={}
        for char in nums:
            if char in dic:
                dic[char]+=1
            else:
                dic[char]=1

        for char in dic:
            if dic[char] > total:
                return char

        """
        :type nums: List[int]
        :rtype: int
        """
        