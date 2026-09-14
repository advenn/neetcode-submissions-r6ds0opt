class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * (len(nums) * 2)
        for i, n in enumerate(nums):
            ans[i] = nums[i]
            ans[i + len(nums)] = nums[i]
        return ans