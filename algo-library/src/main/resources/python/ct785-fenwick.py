from collections import deque  # @- 各数字独立维护先进先出的下标队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minInteger(self, s: str, k: int) -> str:  # @5
        n = len(s)  # @6
        pos = []  # @7
        for d in range(0, 10):  # @8
            pos.append(deque())  # @9
        for i in range(0, n):  # @11
            d = int(s[i])  # @12
            pos[d].append(i)  # @13
        bit = [0] * (n + 1)  # @15
        out = []  # @16
        for i in range(0, n):  # @17
            d = 0  # @18
            while d < 10 and len(out) == i:  # @19
                if pos[d]:  # @20
                    p = pos[d][0]  # @21
                    cost = p  # @22
                    j = p  # @23
                    while j > 0:  # @24
                        cost -= bit[j]  # @25
                        j -= j & -j  # @26
                    if cost <= k:  # @28
                        k -= cost  # @29
                        out.append(str(d))  # @30
                        pos[d].popleft()  # @31
                        j = p + 1  # @32
                        while j <= n:  # @33
                            bit[j] += 1  # @34
                            j += j & -j  # @35
                d += 1  # @39
        return "".join(out)  # @42
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[1-9][0-9]{0,23}",t),"输入数字串无效。")
    return s.minInteger(t,data.range(data.num(),0,1000000000))
