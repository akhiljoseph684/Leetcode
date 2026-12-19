class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        k = 0
        for word in words:
            for char in word:
                if k >= len(s) or char != s[k]:
                    return False
                k += 1
            if k == len(s):
                return True
        return False