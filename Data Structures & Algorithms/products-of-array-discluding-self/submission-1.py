class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pro, left, right = [1] * len(nums), [1] * len(nums), [1] * len(nums)
        a = 1
        for i, n in enumerate(nums):
            left[i] *= a
            a *= n
        a = 1
        for i, n in enumerate(nums[::-1]):
            right[i] *= a
            a *= n
        right = right[::-1]
        for i in range(len(nums)):
            pro[i] = left[i] * right[i]
        return pro
        
