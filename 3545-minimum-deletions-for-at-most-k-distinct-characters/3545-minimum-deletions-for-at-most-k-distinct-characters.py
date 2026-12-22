class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}

        for i in s:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        result = 0
        to_del = len(d) - k

        if to_del < 0:
            return 0

        while to_del:   
            lowest_pair = min(d.items(), key=lambda x: x[1])
            key, value = lowest_pair
            result += value
            del d[key]
            to_del -= 1

        return result