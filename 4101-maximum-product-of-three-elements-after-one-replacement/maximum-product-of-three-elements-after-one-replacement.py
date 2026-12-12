class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        greatest = float("-inf")
        second = float("-inf")
        for num in nums:
            n = abs(num)
            if n >= greatest:
                second = greatest
                greatest = n
            elif greatest >= n >= second:
                second = n
        return 100000 * greatest * second