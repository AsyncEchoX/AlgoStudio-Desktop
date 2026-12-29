import random  # @- 正式接口均匀抽取整数票号。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def __init__(self, n: int = 1, blacklist = ()):  # @8
        self.prepare(n, list(blacklist))  # @9
    def pick(self) -> int:  # @11
        ticket = random.randrange(self.bound)  # @12
        return self.decode(ticket)  # @13
    def prepare(self, n, blacklist):  # @15
        self.bound = n - len(blacklist)  # @16
        self.before = list(blacklist)  # @17
        self.before.sort()  # @18
        size = len(self.before)  # @19
        for i in range(0, size):  # @20
            self.before[i] -= i  # @21
    def decode(self, ticket):  # @24
        lo = 0  # @25
        hi = len(self.before)  # @26
        while lo < hi:  # @27
            mid = (lo + hi) // 2  # @28
            if self.before[mid] <= ticket:  # @29
                lo = mid + 1  # @30
            else:  # @32
                hi = mid  # @33
        return ticket + lo  # @36
    def simulate(self, n: int, blacklist: list[int], tickets: list[int]) -> list[int]:  # @38
        t = len(tickets)  # @39
        self.prepare(n,blacklist)  # @40
        out = [0] * (t)  # @41
        for i in range(0, t):  # @42
            out[i] = self.decode(tickets[i])  # @43
        return out  # @45
# %%
def solve(data, s):
    n=data.range(data.num(),1,1000000000)
    b=data.ints()
    data.check(len(b)>=0 and len(b)<=32,"数据尺寸无效。")
    for x in b: data.range(x,0,n-1)
    t=data.ints()
    data.check(len(t)>=1 and len(t)<=32,"数据尺寸无效。")
    for x in t: data.range(x,0,n-1)
    data.check(len(b)<n and len(set(b))==len(b),"黑名单需互异且至少剩一个合法数。")
    data.check(all(x<n-len(b) for x in t),"票号越界。")
    return s.simulate(n,b,t)
