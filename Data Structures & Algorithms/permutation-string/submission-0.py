class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        remaining = self.resetMap(s1)

        for letter in s2:
            if letter not in remaining:
                remaining = self.resetMap(s1)
                continue
            
            if letter in remaining:
                remaining[letter] -= 1
                if remaining[letter] == 0:
                    del remaining[letter]

            if remaining == {}:
                return True
        
        return False

    def resetMap(self, s1) -> dict:
        final = {}
        for letter in s1:
            if letter in final:
                final[letter] += 1
            else:
                final[letter] = 1
            
        return final