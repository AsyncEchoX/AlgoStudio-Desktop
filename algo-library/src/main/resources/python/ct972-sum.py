class Solution:  # @4 封装解法，每次处理一组独立输入。
    def lastPassenger(self, ids: list[int], names: list[str], weight: list[int], turn: list[int]) -> str:  # @5
        n = len(ids)  # @6
        last = -1  # @7
        for i in range(0, n):  # @8
            total = 0  # @9
            for j in range(0, n):  # @10
                if turn[j] <= turn[i]:  # @11
                    total += weight[j]  # @12
            if total <= 1000 and (last < 0 or turn[i] > turn[last]):  # @15
                last = i  # @16
        return names[last]  # @19
# %%
def solve(data, s):
    id,names,w,t=data.ints(),data.words(),data.ints(),data.ints()
    data.check(len(id) >= 1 and len(id) <= 32 and len(id) == len(names) and len(id) == len(w) and len(id) == len(t),"四列长度无效。")
    n=len(id);data.check(len(set(id))==n and len(set(t))==n,"乘客编号或轮次重复。")
    for name,x,y in zip(names,w,t):data.check(re.fullmatch("[a-zA-Z]{1,16}",name) and 1<=y<=n and x>0 and (y!=1 or x<=1000),"乘客信息无效。")
    return s.lastPassenger(id,names,w,t)
