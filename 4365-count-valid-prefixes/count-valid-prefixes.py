class Solution(object):
    def countValidPrefixes(self, s):
        """
        :type s: str
        :rtype: int
        """
        count = 0
        for i in range(len(s)):
            count0 = 0
            count1 = 0
            for j in range(i + 1):
                if s[j] == "0":
                    count0 += 1
                else:
                    count1 += 1
            if(abs(count0 - count1) <= 1):
                count += 1
        return count