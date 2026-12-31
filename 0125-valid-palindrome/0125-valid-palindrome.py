class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s=s.lower()
        s=''.join(i for i in s if i.isalnum())
        if s==s[::-1]:
            return True
        else: 
            return False
        