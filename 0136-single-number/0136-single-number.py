class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dictionary = {}

        for i in nums:
            if i in dictionary:
                dictionary[i] += 1
            else:
                dictionary[i] = 1

        for k, v in dictionary.items():
            if v == 1:
                return k
            