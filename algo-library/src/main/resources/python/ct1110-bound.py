class Solution:  # @4 封装解法，每次处理一组独立输入。
    def kSimilarity(self, s: str, target: str) -> int:  # @5
        n = len(s)  # @6
        best = n - 1  # @7
        stack = []  # @8
        depth = []  # @9
        stack.append(s)  # @10
        depth.append(0)  # @11
        while stack:  # @12
            cur = stack.pop()  # @13
            steps = depth.pop()  # @14
            wrong = 0  # @15
            i = n  # @16
            for k in range(0, n):  # @17
                if cur[k] != target[k]:  # @18
                    wrong += 1  # @19
                    i = min(i, k)  # @20
            if wrong == 0:  # @23
                best = min(best, steps)  # @24
            if steps + (wrong + 1) // 2 < best:  # @26
                for j in range(i + 1, n):  # @27
                    if cur[j] == target[i] and cur[j] != target[j]:  # @28
                        a = list(cur)  # @29
                        a[i] = cur[j]  # @30
                        a[j] = cur[i]  # @31
                        next = "".join(a)  # @32
                        stack.append(next)  # @33
                        depth.append(steps + 1)  # @34
        return best  # @39
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-f]{1,8}",a) and sorted(a)==sorted(b),"两个字符串必须是合法变位词。")
    return s.kSimilarity(a,b)
