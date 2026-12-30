class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        d = {}

        for i in arr:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1

        d_list = []

        for key,val in d.items():
            if val == 1:
                d_list.append(key)

        if k <= len(d_list):
            return d_list[k-1]
        else:
            return ""

        # unique = [x for x, count in Counter(arr).items() if count == 1]

        # return unique[k - 1] if k <= len(unique) else ""