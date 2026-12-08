class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = []
        
        for st in strs:
            cur = {}
            for letter in st:
                if letter in cur:
                    cur[letter] += 1
                else:
                    cur[letter] = 1
            data.append(cur)
        
        usedI = {}
        final = []
        for i in range(len(data)):
            if i in usedI:
                continue

            cur = [strs[i]]
            for j in range(i+1, len(data)):
                if data[i] == data[j]:
                    usedI[j] = 0
                    cur.append(strs[j])

            final.append(cur)
            usedI[i] = 0
        
        print(final)
        return final
