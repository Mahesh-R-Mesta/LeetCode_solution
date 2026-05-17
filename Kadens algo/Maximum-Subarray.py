1import math
2class Solution:
3    def maxSubArray(self, nums: List[int]) -> int:
4        largest_sum = nums[0]
5        sum = 0
6        for i in range(0,len(nums)):
7            sum+=nums[i]
8            largest_sum = max(largest_sum,sum)
9            if sum <= 0:
10                sum=0
11        return largest_sum
12
13
14        