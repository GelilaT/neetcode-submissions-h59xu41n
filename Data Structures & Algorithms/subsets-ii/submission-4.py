class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        ans = set()
        nums.sort()
        def backtrack(i, path):

            if i >= len(nums):
                ans.add(tuple(path))
                return

            backtrack(i + 1, path)
            backtrack(i + 1, path + [nums[i]])
            

        backtrack(0, [])
        return [list(val) for val in ans]
