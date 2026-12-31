class Solution(object):
    def isAnagram(self, s, t):
        letters="qwertyuioplkjhgfdsazxcvbnm"
        for i in letters:
            if s.count(i)!=t.count(i):
                return False
        return True
            
        