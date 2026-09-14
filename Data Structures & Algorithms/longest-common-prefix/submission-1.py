class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for i in range(len(strs[0])):
            char = strs[0][i]

            for w in range(1, len(strs)):
                if len(strs[w]) <= i or char != strs[w][i]:
                    return strs[0][:i]
        return strs[0]