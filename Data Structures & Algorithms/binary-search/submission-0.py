class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)
        while True:
            
            middleI = (r - l) // 2
            if nums[middleI] == target:
                return middleI
            if middleI == l or middleI == r:
                return -1

            if nums[middleI] > target:
                r = middleI
            else:
                l = middleI
