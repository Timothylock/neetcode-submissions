class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [3,4,5,6,1,2]
        # [1,2,3,4,5,6]

        # Case: Cut is Left: M < R
        # Case: Cut is Right: M > R
        
        # Cut Left:
        #     T >= L -> Left Side
        #     T < M  -> Left Side
        #     T > M  -> Right Side

        # Cut Right:
        #     T <= R -> Right Side
        #     T > M  -> Right Side
        #     T < M  -> Left Side


        if len(nums) == 1 and nums[0] == target:
            return 0

        l, r = 0, len(nums) - 1
        while l < r:
            valL = nums[l]
            m = (l + r) // 2
            valM = nums[m]
            valR = nums[r]

            if valL == target:
                return l
            elif valM == target:
                return m
            elif valR == target:
                return r

            if valM < valR:
                if target > valL or target < valM:
                    r = m - 1
                elif target > valM:
                    l = m + 1
                else:
                    print("hmm")
            else:
                if target < valR or target > valM:
                    l = m + 1
                elif target < valM:
                    r = m - 1
                else:
                    print("hmm2")
        
        return -1
