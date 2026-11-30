class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        zero_count = nums.count(0)
        total = 1

        if zero_count >= 2:
            return [0] * len(nums)

        for num in nums:
            if num != 0:
                total *= num

        ans = []

        for num in nums:
            if zero_count == 1:
                ans.append(total if num == 0 else 0)
            else:
                ans.append(int (total * pow(num, -1)))

        return ans
