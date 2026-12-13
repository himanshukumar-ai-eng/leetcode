class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

            if freq[num] > n // 2:
                return num