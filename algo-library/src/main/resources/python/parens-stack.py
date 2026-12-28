from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestValidParentheses(self, s: str) -> int:  # @5
        st = deque()  # @6
        st.append(-1)  # @7
        best = 0  # @8
        for i in range(len(s)):  # @9
            if s[i] == '(':  # @10
                st.append(i)  # @11
            else:  # @12
                st.pop()  # @13
                if not st:  # @14
                    st.append(i)  # @15
                else:  # @16
                    boundary = st[-1]  # @17
                    best = max(best, i - boundary)  # @18
        return best  # @22
# %%
def solve(data, s):
    text = data.line()
    data.check(re.fullmatch('[()]{0,80}', text), '仅接受至多 80 个圆括号')
    return s.longestValidParentheses(text)
