class Solution(object):
    def countValidPrefixes(self, s):
        """
        :type s: str
        :rtype: int
        """
        count = 0
        count0 = 0
        count1 = 0
        for i in range(len(s)):
            if s[i] == "0":
                count0 += 1
            else:
                count1 += 1
            if(abs(count0 - count1) <= 1):
                count += 1
        return count