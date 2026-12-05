class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for char in s:
            if len(stack) > 0:
                diff = abs(ord(stack[-1]) - ord(char))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(char)
        return "".join(stack)