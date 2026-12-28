from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isValid(self, s: str) -> bool:  # @5
        need = deque()  # @6
        for i in range(len(s)):  # @7
            c = s[i]  # @8
            if c == '(' or c == '[' or c == '{':  # @9
                closing = ')' if c == '(' else ']' if c == '[' else '}'  # @10
                need.append(closing)  # @11
            else:  # @12
                if not need or need[-1] != c:  # @13
                    return False  # @14
                need.pop()  # @16
        return not need  # @19
# %%
def solve(data, s):
    a = data.line()
    data.check(len(a) <= 128 and all('()[]{}'.find(c) >= 0 for c in a), '只允许六种括号，最多 128 个字符')
    return s.isValid(a)
