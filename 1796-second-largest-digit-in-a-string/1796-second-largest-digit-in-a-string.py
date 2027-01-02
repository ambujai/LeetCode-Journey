class Solution:
    def secondHighest(self, s: str) -> int:
        seen = set()
        result = []
        for c in s:
            if c not in seen and c.isdigit():
                seen.add(c)
                result.append(int(c))


        return sorted(result)[-2] if len(result) >= 2 else -1