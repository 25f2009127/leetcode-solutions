class Solution(object):
    def intersect(self, nums1, nums2):
        num1={}
        num2={}
        result=[]
        for digit in nums1:
            if digit in num1:
                num1[digit]+=1
            else:
                num1[digit]=1
        for digit in nums2:
            if digit in num2:
                num2[digit]+=1
            else:
                num2[digit]=1
        for digit in num1:
            count = min(num2.get(digit,0),num1[digit])
            result.extend([digit]*count)
        return result
                


        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        