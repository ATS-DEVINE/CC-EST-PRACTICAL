class Solution(object):
    def rob(self, nums):
        if len(nums) == 1:
            return nums[0]
        def rob_line(arr):
            prev1, prev2 = 0, 0
            for num in arr:
                temp = max(prev1, prev2 + num)
                prev2 = prev1
                prev1 = temp
            return prev1
        case1 = rob_line(nums[:-1])
        case2 = rob_line(nums[1:])
        return max(case1, case2)
