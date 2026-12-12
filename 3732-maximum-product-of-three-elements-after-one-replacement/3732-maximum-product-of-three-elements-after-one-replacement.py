class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        first = 0
        second = 0

        for num in nums:
            num = abs(num)

            if num > first:
                second = first
                first = num
            elif num> second:
                second = num
        return first * second * 10**5
        