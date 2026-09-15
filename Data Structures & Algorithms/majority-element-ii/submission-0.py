class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        return [num for num, freq in c.items() if freq > len(nums) // 3]