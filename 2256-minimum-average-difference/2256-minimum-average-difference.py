class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        n = len(nums)
        total = sum(nums)
        prefix = 0
        result = float('inf')
        index = 0

        for i in range(n):
            prefix += nums[i]

            a1 = prefix // (i+1)

            if i == n-1:
                a2 = 0
            else:
                a2 = (total-prefix) // (n-i-1)

            temp = abs(a1-a2)

            if temp < result:
                result = temp
                index = i

        return index
        