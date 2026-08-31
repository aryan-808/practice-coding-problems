class Solution:
    def longestValidParentheses(self, s: str) -> int:
        if len(s)==0:
            return 0
        ans=0
        stack = [-1]

        for i in range(len(s)):

            if s[i] == "(":
                stack.append(i)

            else:
                stack.pop()

                if len(stack) == 0:
                    stack.append(i)
                else:
                    ans = max(ans, i - stack[-1])
        return ans