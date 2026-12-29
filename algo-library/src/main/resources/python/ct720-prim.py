class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumCost(self, n: int, connections: list[list[int]]) -> int:  # @5
        cost = 0  # @6
        inside = [0] * (n + 1)  # @7
        inside[1] = 1  # @8
        for i in range(1, n):  # @9
            price = 100001  # @10
            city = -1  # @11
            for e in connections:  # @12
                if inside[e[0]] != inside[e[1]] and e[2] < price:  # @13
                    price = e[2]  # @14
                    city = e[0] if inside[e[0]] == 0 else e[1]  # @15
            if city < 0:  # @18
                return -1  # @19
            inside[city] = 1  # @21
            cost += price  # @22
        return cost  # @24
# %%
def solve(data, s):
    n=data.range(data.num(),1,7)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=16 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,100000)
    for u,v,w in a: data.check(1<=u<=n and 1<=v<=n and u!=v,"道路端点无效。")
    return s.minimumCost(n,a)
