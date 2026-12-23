class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        def traversal(s):
            count = 0
            new_str = ""
            prev = s[0]

            for char in s:
                if prev == char:
                    count += 1
                else:
                    new_str += str(count) + prev
                    prev = char
                    count = 1

            new_str += str(count) + prev
            return new_str

        s = "1"

        for i in range(n - 1):
            s = traversal(s)

        return s