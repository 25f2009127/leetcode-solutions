class Solution(object):
    def isPalindrome(self, s):
        new_s=''
        for char in range(len(s)):
            if s[char].isalnum():
                new_s+=s[char].lower()
        if new_s==new_s[::-1]:
            return True
        else:
            return False
        """
        :type s: str
        :rtype: bool
        """
        