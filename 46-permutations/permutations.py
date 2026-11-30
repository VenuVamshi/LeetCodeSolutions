class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []
        n = len(nums)
        def get_permute(level):
            if level == n:
                ans.append(nums.copy())
                return

            for i in range(level,n):
                nums[level],nums[i] = nums[i],nums[level]
                get_permute(level+1)
                nums[level],nums[i] = nums[i],nums[level]
        get_permute(0)
        return ans