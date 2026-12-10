class Solution(object):
    def singleNumber(self, nums):
        dic = {}
        for char in nums:
            if char in dic:
                dic[char]+=1
            else:
                dic[char]=1
        for char in dic:
            if dic[char] == 1:
                return char
        """
        :type nums: List[int]
        :rtype: int
        """
        