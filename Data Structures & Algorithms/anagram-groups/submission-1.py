import string

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        data = []
        for st in strs:
            cur = [0] * 26
            for letter in st:
                pos = string.ascii_lowercase.index(letter)
                cur[pos] += 1
            data.append(cur)

        used = []  
        final = []
        for i in range(len(data)):
            if i in used:
                continue

            cur = [strs[i]]
            for j in range(i+1, len(data)):
                if data[j] == data[i]:
                    cur.append(strs[j])
                    used.append(j)
            
            final.append(cur)
        
        return final
