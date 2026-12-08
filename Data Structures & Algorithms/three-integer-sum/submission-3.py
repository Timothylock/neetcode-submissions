class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums[i] + nums[j] + nums[k] == 0
        # nums[i] + nums[j] == -nums[k]

        # EC: -1, -1, 2  |      -1 + -1 == -2
        nums.sort()
        
        dic = {}
        for i in range(len(nums)):
            dic[nums[i]] = i

        res = []

        for i in range(len(nums)):
            first = nums[i]

            # EC: Same as prev num
            if i > 0 and first == nums[i - 1]:
                continue 
                
            for j in range(i + 1, len(nums)):
                second = nums[j]

                # second + first + extra = 0
                # second + first = -extra
                # -(second + first) = extra
                compliment = -1*(second + first)

                if compliment in dic and dic[compliment] > j:
                    print(i, j, dic[compliment])
                    res.append([first, second, compliment])

        return res

