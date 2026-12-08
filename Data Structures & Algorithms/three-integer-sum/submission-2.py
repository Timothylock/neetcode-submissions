class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums[i] + nums[j] + nums[k] == 0
        # nums[i] + nums[j] == -nums[k]

        # EC: -1, -1, 2  |      -1 + -1 == -2
        dic = {}
        for num in nums:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1

        deduped = list(set(nums))
        deduped.sort()

        res = []
        # [lowest, low, higher]. never [lowest, higher, lower] because that implies we already did the first part and already have the pair
        for i in range(len(deduped)):
            goal = deduped[i] * -1

            # EC: Allow starting from dup
            if dic[deduped[i]] >= 2:
                skip = 0
            else:
                skip = 1

            for j in range(i + skip, len(deduped)):
                cur = deduped[j]
                compliment = goal - cur
                # EC
                if compliment < cur:
                    continue

                if compliment in dic:
                    # EC comp is equal to cur. Only allow if two instances
                    
                    if compliment == cur and dic[cur] < 2:
                        continue
                    
                    if skip == 0 and compliment == cur and dic[cur] < 3:
                        continue

                    res.append([deduped[i], cur, compliment])

        
        return res