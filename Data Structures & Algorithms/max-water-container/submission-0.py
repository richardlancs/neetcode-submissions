class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largest = 0
        li, ri = 0, len(heights) - 1
        while li < ri:
            area = (ri - li) * min(heights[li], heights[ri])
            if area > largest:
                largest = area
            if heights[li] < heights[ri]:
                li += 1
            else:
                ri -= 1
        
        return largest
            