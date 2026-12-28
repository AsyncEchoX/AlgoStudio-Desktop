from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def wordBreak(self, s: str, words: list[str]) -> bool:  # @5
        n = len(s)  # @6
        ok = [False] * (n + 1)  # @7
        ok[0] = True  # @8
        q = deque()  # @9
        q.append(0)  # @10
        while q:  # @11
            i = q.popleft()  # @12
            if i == n:  # @13
                return True  # @14
            k = 0  # @- 把右侧计算结果保存到 k。
            while k < len(words):  # @16
                word = words[k]  # @17
                j = i + len(word)  # @18
                if j <= n and not ok[j] and s.startswith(word, i):  # @19
                    ok[j] = True  # @20
                    q.append(j)  # @21
                k += 1  # @- 更新 k，供下一步使用。
        return ok[n]  # @25
# %%
def solve(data, s):
    textValue = data.line()
    words = data.words()
    data.check(re.fullmatch('[a-z]{0,40}', textValue) and len(words) <= 16, '目标最多 40 个小写字母，字典最多 16 个词')
    for w in words:
        data.check(re.fullmatch('[a-z]{1,20}', w), '字典词需要 1～20 个小写字母')
    return s.wordBreak(textValue, list(words))
