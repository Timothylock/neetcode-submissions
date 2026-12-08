class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lower, upper = 1, max(piles)

        while lower <= upper:
            middle = (upper + lower) // 2
            

            req = self.hoursRequired(piles, middle)
            print(middle, req)
            if req == h:
                return middle
            elif req < h:
                upper = middle - 1
            else:
                lower = middle + 1
        
        print("shit")
        return middle + 1

    def hoursRequired(self, piles, rate) -> int:
        hours = 0
        for slot in piles:
            hours += math.ceil(slot / rate)
        
        return hours