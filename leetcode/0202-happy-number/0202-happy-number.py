class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            total = 0
            seen.add(n)
            for digit in str(n):
                total += int(digit)**2
            n = total
        return True
            
        """
        :type n: int
        :rtype: bool
        """
        