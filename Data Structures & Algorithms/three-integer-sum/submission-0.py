class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sols = []
        for i, b in enumerate(nums):
            if i > 0 and b == nums[i - 1]:
                continue
            li, ri = i + 1, len(nums) - 1
            while li < ri:
                need = -b - nums[li]
                if need == nums[ri]:
                    sols.append([b, nums[li], nums[ri]])
                    li += 1
                    while li < ri and nums[li] == nums[li - 1]:
                        li += 1
                elif need < nums[ri]:
                    ri -= 1
                else:
                    li += 1
        return sols