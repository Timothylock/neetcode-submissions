class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        cur = 0
        while len(stones) > 0:
            cur = abs(cur - heapq.heappop_max(stones))

        return cur