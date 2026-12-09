class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [-1] * (n + 1)
        def move(n) :
            if memo[n] != -1 :
                return memo[n]
            if n == 0 :
                return 1
            if n < 0 :
                return 0
            answer = move(n - 1) + move(n - 2)
            memo[n] = answer
            return answer
        return move(n)