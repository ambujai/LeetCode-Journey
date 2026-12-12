class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        nums.sort()
        n = len(nums)

        return 10**5 * max([
         nums[0]*nums[1],
         nums[-1]*nums[-2],
         -nums[0]*nums[-1] 
         ])