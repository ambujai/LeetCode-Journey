class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s += " "
        lol = []
        c = ""
        for i in range(len(s)):
            if s[i] != " ":
                c += s[i]
            elif s[i] == " " and s[i-1] != " ":
                lol.append(c)
                c = ""
        return len(lol[-1])

