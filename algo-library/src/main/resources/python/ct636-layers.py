class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumJumps(self, forbidden: list[int], a: int, b: int, x: int) -> int:  # @5
        limit = x + a + b  # @6
        for p in forbidden:  # @7
            limit = max(limit, p + a + b)  # @8
        ban = [0] * (limit + 1)  # @10
        for p in forbidden:  # @11
            ban[p] = 1  # @12
        size = 2 * (limit + 1)  # @14
        curr = [0] * (size)  # @15
        curr[0] = 1  # @16
        for steps in range(0, size):  # @17
            next = [0] * (size)  # @18
            for id in range(0, size):  # @19
                if curr[id] == 1:  # @20
                    pos = id // 2  # @21
                    if pos == x:  # @22
                        return steps  # @23
                    for d in range(0, 2):  # @25
                        if d == 0 or id % 2 == 0:  # @26
                            p = pos + a if d == 0 else pos - b  # @27
                            if p >= 0 and p <= limit and ban[p] == 0:  # @28
                                to = 2 * p + d  # @29
                                next[to] = 1  # @30
            curr = next  # @36
        return -1  # @38
# %%
def solve(data, s):
    f=data.ints()
    a,b,x = data.range(data.num(),1,10),data.range(data.num(),1,10),data.range(data.num(),0,20)
    data.check(len(f)<=10 and len(set(f))==len(f),"禁区列表无效。")
    for i in f: data.check(1<=i<=20 and i!=x,"禁区位置无效。")
    return s.minimumJumps(f,a,b,x)
