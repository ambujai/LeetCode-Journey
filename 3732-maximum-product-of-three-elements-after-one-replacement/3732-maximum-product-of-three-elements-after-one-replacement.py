class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        nums.sort()
        n = len(nums)

        candi=[ nums[0]*nums[1], nums[-1]*nums[-2], -nums[0]*nums[-1] ]
        return 10**5 * max(candi)