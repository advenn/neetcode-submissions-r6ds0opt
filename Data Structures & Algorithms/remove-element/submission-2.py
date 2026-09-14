class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:

        l, r = 0, len(nums) - 1
        old_len  = len(nums)
        while l < r:
            if nums[l] == val:
                while l < r and nums[r] == val:
                    r -= 1
                
                nums[l], nums[r] = nums[r], nums[l]

            l += 1

        # print(nums)
        while nums and nums[-1] == val:
            nums.pop()
        return len(nums)