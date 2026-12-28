from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def decodeString(self, s: str, limit: int = 100_000) -> str:  # @9
        counts = deque()  # @10
        prefixes = deque()  # @11
        cur = []  # @12
        count = 0  # @13
        for i in range(len(s)):  # @14
            c = s[i]  # @15
            if c >= '0' and c <= '9':  # @16
                count = count * 10 + ord(c) - ord('0')  # @17
                if count < 1 or count > 300:  # @18
                    raise ValueError('倍数必须在 1 至 300，不能用前导零')  # @- 输入校验未通过，倍数必须在 1 至 300，不能用前导零。
            elif c == '[':  # @19
                if count == 0:  # @20
                    raise ValueError('左括号之前缺少倍数')  # @- 输入校验未通过，左括号之前缺少倍数。
                counts.append(count)  # @21
                prefixes.append(cur)  # @22
                count = 0  # @23
                cur = []  # @24
            elif c == ']':  # @25
                if count != 0 or not counts:  # @26
                    raise ValueError('右括号位置不合法')  # @- 输入校验未通过，右括号位置不合法。
                times = counts.pop()  # @27
                parent = prefixes.pop()  # @28
                if len(parent) + len(cur) * times > limit:  # @29
                    raise ValueError('解码结果超过 ' + str(limit) + ' 个字符')  # @- 指出发生异常的操作及其具体原因。
                parent.extend(cur * times)  # @30
                cur = parent  # @- 外层前缀现在包含刚展开的片段，后续字符继续追加到它的末尾。
            else:  # @31
                if count != 0 or not c.isalpha():  # @32
                    raise ValueError('数字后应紧跟左括号，普通字符只能用字母')  # @- 输入校验未通过，数字后应紧跟左括号，普通字符只能用字母。
                if len(cur) >= limit:  # @33
                    raise ValueError('解码结果超过 ' + str(limit) + ' 个字符')  # @- 指出发生异常的操作及其具体原因。
                cur.append(c)  # @34
        if count != 0 or counts:  # @37
            raise ValueError('有未完成的数字或分组')  # @- 输入校验未通过，有未完成的数字或分组。
        return ''.join(cur)  # @38
# %%
def solve(data, s):
    text = data.line()
    data.check(len(text) <= 128, '编码长度最多为 128')
    return s.decodeString(text, 1024)
