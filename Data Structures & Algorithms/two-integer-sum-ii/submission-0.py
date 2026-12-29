class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        li, ri = 0, len(numbers) - 1
        while li < ri:
            need = target - numbers[li]
            if need == numbers[ri]:
                return [li + 1, ri + 1]
            elif need < numbers[ri]:
                ri -= 1
            else:
                li += 1
        return -1
            