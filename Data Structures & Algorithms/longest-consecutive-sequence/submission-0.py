class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for a in seen:
            if a - 1 not in seen:
                current = 1
                while a + 1 in seen:
                    current += 1
                    a += 1
                if current > longest:
                    longest = current
        return longest