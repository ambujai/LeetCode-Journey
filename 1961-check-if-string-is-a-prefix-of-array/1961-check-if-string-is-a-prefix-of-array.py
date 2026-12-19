class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        for word in words:
            if s[idx : idx + len(word)] == word:
                idx += len(word)
            else:
                return False

            if idx == len(s):
                return True

        return False