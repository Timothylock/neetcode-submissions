class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [3,4,5,6,1,2]
        # [1,2,3,4,5,6]

        # Case 1: L < T, M < T -> Right  [1,2,3,4,5,6] T=5
        # Case 2: L > T, M < T -> Right  [5,6,1,2,3,4] T=2
        # Case 3: L < T, M > T -> Left   [1,2,3,4,5,6] T=2
        # Case 4: L > T, M > T -> Right  [3,4,5,6,1,2] T=1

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

            if valL < target and valM < target:
                l = m + 1
            elif valL > target:
                l = m + 1
            else:
                r = m - 1
        
        return -1
