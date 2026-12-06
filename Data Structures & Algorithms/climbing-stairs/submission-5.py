class Solution:
    def climbStairs(self, n: int) -> int:

        memo = {}
        def dp(n):

            if n <= 2:
                return n

            if n in memo:
                return memo[n]

            memo[n] = dp(n - 1) + dp(n - 2)
            return dp(n - 1) + dp(n - 2)

        return dp(n)

        