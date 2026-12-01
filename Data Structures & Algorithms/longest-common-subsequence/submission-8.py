class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        t1, t2 = len(text1), len(text2)
        memo = [[-1] * t2 for _ in range(t1)]
        def lcs(t1, t2) :
            if t1 < 0 or t2 < 0 :
                return 0
            if memo[t1][t2] != -1 :
                return memo[t1][t2]
            if text1[t1] == text2[t2] :
                answer = lcs(t1-1, t2-1) + 1
            else :
                answer = max(lcs(t1-1, t2), lcs(t1, t2-1))
                memo[t1][t2] = answer
            return answer
        return lcs(t1 -1 , t2 - 1)