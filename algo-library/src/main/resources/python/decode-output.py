from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def decodeString(self, s: str, limit: int = 100_000) -> str:  # @8
        starts = deque()  # @9
        counts = deque()  # @10
        out = []  # @11
        count = 0  # @12
        for i in range(len(s)):  # @13
            c = s[i]  # @14
            if c >= '0' and c <= '9':  # @15
                count = count * 10 + ord(c) - ord('0')  # @16
                if count < 1 or count > 300:  # @17
                    raise ValueError('倍数必须为 1 到 300 且不能有前导零')  # @- 输入校验未通过，倍数必须为 1 到 300 且不能有前导零。
            elif c == '[':  # @18
                if count == 0:  # @19
                    raise ValueError('左括号缺少倍数')  # @- 输入校验未通过，左括号缺少倍数。
                starts.append(len(out))  # @20
                counts.append(count)  # @21
                count = 0  # @22
            elif c == ']':  # @23
                if count != 0 or not starts:  # @24
                    raise ValueError('右括号位置不合法')  # @- 输入校验未通过，右括号位置不合法。
                left = starts.pop()  # @25
                times = counts.pop()  # @26
                end = len(out)  # @27
                if left + (end - left) * times > limit:  # @28
                    raise ValueError('展开结果过长')  # @- 输入校验未通过，展开结果过长。
                k = 1  # @- 把右侧计算结果保存到 k。
                while k < times and left < end:  # @29
                    for j in range(left, end):  # @30
                        out.append(out[j])  # @31
                    k += 1  # @- 更新 k，供下一步使用。
            else:  # @34
                if count != 0 or not c.isalpha() or len(out) == limit:  # @35
                    raise ValueError('需要合法分组、字母且展开不能过长')  # @- 输入校验未通过，需要合法分组、字母且展开不能过长。
                out.append(c)  # @36
        if count != 0 or starts:  # @39
            raise ValueError('倍数或分组未完成')  # @- 输入校验未通过，倍数或分组未完成。
        return ''.join(out)  # @40
# %%
def solve(data, s):
    text = data.line()
    data.check(len(text) <= 128, '编码长度最多为 128')
    return s.decodeString(text, 1024)
