class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums) 
        if n == 1:
            return nums[-1]

        memo = {}
        def dp(i, flag):

            if i >= n or (flag and i == n - 1):
                return 0

            if (i, flag) in memo:
                return memo[(i, flag)]

            memo[(i, flag)] = max(nums[i] + dp(i + 2, flag), dp(i + 1, flag))

            return memo[(i, flag)]

        return max(dp(0, True), dp(1, False))


            

            
        