import random  # @- 正式接口均匀抽取整数票号。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def __init__(self, n: int = 1, blacklist = ()):  # @8
        self.prepare(n, list(blacklist))  # @9
    def pick(self) -> int:  # @11
        ticket = random.randrange(self.bound)  # @12
        return self.decode(ticket)  # @13
    def prepare(self, n, blacklist):  # @15
        self.bound = n - len(blacklist)  # @16
        self.redirect = {}  # @17
        denied = set()  # @18
        for x in blacklist:  # @19
            denied.add(x)  # @20
        tail = n - 1  # @22
        for x in blacklist:  # @23
            if x < self.bound:  # @24
                while tail in denied:  # @25
                    tail -= 1  # @26
                self.redirect[x] = tail  # @28
                tail -= 1  # @29
    def decode(self, ticket):  # @33
        return self.redirect.get(ticket,ticket)  # @34
    def simulate(self, n: int, blacklist: list[int], tickets: list[int]) -> list[int]:  # @36
        t = len(tickets)  # @37
        self.prepare(n,blacklist)  # @38
        out = [0] * (t)  # @39
        for i in range(0, t):  # @40
            out[i] = self.decode(tickets[i])  # @41
        return out  # @43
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
