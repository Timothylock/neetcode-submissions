class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        cur = 0
        while len(stones) > 0:
            n = heapq.heappop_max(stones)
            print(cur, n, abs(cur - n))
            cur = abs(cur - n)

        return cur