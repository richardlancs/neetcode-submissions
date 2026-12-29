class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        g = {}
        for n in nums:
            g[n] = g.get(n, 0) + 1
        
        g = sorted(g, key=g.get, reverse=True)
        return g[:k]
