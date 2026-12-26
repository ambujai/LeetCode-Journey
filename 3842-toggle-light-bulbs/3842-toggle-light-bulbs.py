class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = {}

        for i in bulbs:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1

        result = []
        for k,v in d.items():
            if v % 2 != 0:
                result.append(k)
        
        return sorted(result)
            