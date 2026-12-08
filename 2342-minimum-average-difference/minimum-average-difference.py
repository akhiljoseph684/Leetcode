class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        arr1 = [0] * n
        arr2 = [0] * n
        sum1 = 0
        sum2 = 0
        for i in range(n):
            sum1 += nums[i]
            arr1[i] = sum1 / (i + 1)
            sum2 += nums[n - i - 1]
            arr2[n - i - 1] = sum2 / (i + 1)
        arr2.append(0)
        low = float('inf')
        idx = 0
        for i in range(n):
            num = abs(arr1[i] - arr2[i + 1])
            if low > num:
                low = num
                idx = i
        return idx