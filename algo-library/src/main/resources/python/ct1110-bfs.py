from collections import deque  # @- 按交换次数逐层取出状态。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def kSimilarity(self, s: str, target: str) -> int:  # @5
        n = len(s)  # @6
        q = deque()  # @7
        seen = set()  # @8
        seen.add(s)  # @9
        q.append(s)  # @10
        steps = 0  # @11
        while q:  # @12
            size = len(q)  # @13
            for k in range(0, size):  # @14
                cur = q.popleft()  # @15
                if cur == target:  # @16
                    return steps  # @17
                i = 0  # @19
                while cur[i] == target[i]:  # @20
                    i += 1  # @21
                for j in range(i + 1, n):  # @23
                    if cur[j] == target[i] and cur[j] != target[j]:  # @24
                        a = list(cur)  # @25
                        a[i] = cur[j]  # @26
                        a[j] = cur[i]  # @27
                        next = "".join(a)  # @28
                        if next not in seen:  # @29
                            seen.add(next)  # @30
                            q.append(next)  # @31
            steps += 1  # @36
        return -1  # @38
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-f]{1,8}",a) and sorted(a)==sorted(b),"两个字符串必须是合法变位词。")
    return s.kSimilarity(a,b)
