class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        wordDict = set(wordDict)
        f = [False] * (len(s)+1)
        f[0] = True
        for i in range(1,len(s)+1):
            for k in range(i):
                if f[k] and s[k:i] in wordDict:
                    f[i] = True
        return f[-1]