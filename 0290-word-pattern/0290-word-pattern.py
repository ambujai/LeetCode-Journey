class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        d ={}
        used = set()

        for i in range(len(pattern)):
            if pattern[i] not in d:
                if words[i] in used:
                    return False

                d[pattern[i]] = words[i]
                used.add(words[i])

            else:
                if d[pattern[i]] != words[i]:
                    return False
        return True